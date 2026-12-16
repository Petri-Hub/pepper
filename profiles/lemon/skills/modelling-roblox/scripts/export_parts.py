"""Split an asset into parts, decimate each to a budget and export one FBX for Roblox.

Tested on 5.3.1 only; verify on the sandbox's Blender.

    blender -b model.blend --python-exit-code 1 --python export_parts.py -- \
        --out /abs/path/asset.fbx [--parts parts.json] [--target 15000] \
        [--bake normal,color] [--bake-parts Head,Torso] [--size 1024] [--json]

Without --parts, every asset object (renderable mesh, text or curve, name not starting with "_")
is one part. parts.json groups objects and sets budgets per part:

    {"Head":  {"objects": ["Head", "Brow"], "target": 12000},
     "Hands": {"objects": ["Hand_L", "Hand_R"], "protect": true}}

A protected part is never decimated. A part with several materials becomes one object per
material, unless --bake color bakes it into one texture. No part may leave with more than 20,000
triangles: the script exits 1 and writes no FBX. The open .blend is left as it was; the exported
objects are also saved next to the FBX as <name>.export.blend, to run checks.py on.
"""

import argparse
import json
import os
import re
import sys

import bmesh
import bpy
import numpy as np
from mathutils.bvhtree import BVHTree

HARD_LIMIT = 20000


def is_asset(obj):
    return (obj.type in {"MESH", "FONT", "CURVE"} and not obj.hide_render
            and not obj.name.startswith("_"))


def new_object(name, mesh):
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.scene.collection.objects.link(obj)
    return obj


def join_evaluated(name, objects, depsgraph):
    """One world-space mesh object from the objects, modifiers applied."""
    bm, materials = bmesh.new(), []
    for source in objects:
        mesh = bpy.data.meshes.new_from_object(source.evaluated_get(depsgraph))
        mesh.transform(source.matrix_world)
        if source.matrix_world.determinant() < 0:
            mesh.flip_normals()
        remap = []
        for material in list(mesh.materials) or [None]:
            if material is None:
                material = (bpy.data.materials.get("Default")
                            or bpy.data.materials.new("Default"))
            if material not in materials:
                materials.append(material)
            remap.append(materials.index(material))
        indices = [remap[min(p.material_index, len(remap) - 1)] for p in mesh.polygons]
        first = len(bm.faces)
        bm.from_mesh(mesh)
        bm.faces.ensure_lookup_table()
        for offset, index in enumerate(indices):
            bm.faces[first + offset].material_index = index
        bpy.data.meshes.remove(mesh)
    out = bpy.data.meshes.new(name)
    bm.to_mesh(out)
    bm.free()
    for material in materials:
        out.materials.append(material)
    return new_object(name, out)


def split_by_material(obj):
    used = sorted({p.material_index for p in obj.data.polygons})
    materials = list(obj.data.materials)
    pieces = []
    for index in used:
        bm = bmesh.new()
        bm.from_mesh(obj.data)
        bmesh.ops.delete(bm, context="FACES",
                         geom=[f for f in bm.faces if f.material_index != index])
        for face in bm.faces:
            face.material_index = 0
        material = materials[index]
        name = obj.name if len(used) == 1 else f"{obj.name}_{material.name}"
        mesh = bpy.data.meshes.new(name)
        bm.to_mesh(mesh)
        bm.free()
        mesh.materials.append(material)
        pieces.append((name, mesh))
    old = obj.data
    bpy.data.objects.remove(obj)
    bpy.data.meshes.remove(old)
    return [new_object(name, mesh) for name, mesh in pieces]


def triangles(mesh):
    mesh.calc_loop_triangles()
    return len(mesh.loop_triangles)


def triangulate(mesh):
    bm = bmesh.new()
    bm.from_mesh(mesh)
    bmesh.ops.triangulate(bm, faces=bm.faces[:])
    bm.to_mesh(mesh)
    bm.free()


def decimate(obj, target):
    for _ in range(3):
        count = triangles(obj.data)
        if count <= target:
            return
        modifier = obj.modifiers.new("Decimate", "DECIMATE")
        modifier.ratio = 0.98 * target / count
        modifier.use_collapse_triangulate = True
        depsgraph = bpy.context.evaluated_depsgraph_get()
        mesh = bpy.data.meshes.new_from_object(obj.evaluated_get(depsgraph))
        obj.modifiers.clear()
        old, obj.data = obj.data, mesh
        bpy.data.meshes.remove(old)


def deviation(high, low):
    """Largest distance from the high surface's vertices to the low surface, over its diagonal."""
    tree = BVHTree.FromPolygons([v.co for v in low.data.vertices],
                                [p.vertices[:] for p in low.data.polygons])
    co = np.array([v.co for v in high.data.vertices])
    sample = co[:: max(1, len(co) // 5000)]
    worst = max(tree.find_nearest(p)[3] for p in sample)
    return float(worst / max(np.linalg.norm(co.max(0) - co.min(0)), 1e-9))


def select_only(objects, active):
    for obj in bpy.context.view_layer.objects:
        obj.select_set(False)
    for obj in objects:
        obj.select_set(True)
    bpy.context.view_layer.objects.active = active


def bake(high, low, passes, size, folder, stem):
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.samples = 4
    if not low.data.uv_layers:
        low.data.uv_layers.new(name="UVMap")
        select_only([low], low)
        bpy.ops.object.mode_set(mode="EDIT")
        bpy.ops.mesh.select_all(action="SELECT")
        bpy.ops.uv.smart_project(island_margin=0.02)
        bpy.ops.object.mode_set(mode="OBJECT")

    material = bpy.data.materials.new(f"{low.name}_baked")
    material.use_nodes = True
    tree = material.node_tree
    bsdf = next(n for n in tree.nodes if n.type == "BSDF_PRINCIPLED")
    source_material = high.data.materials[0]
    low.data.materials.clear()
    low.data.materials.append(material)
    for polygon in low.data.polygons:
        polygon.material_index = 0
        polygon.use_smooth = True

    co = np.array([v.co for v in high.data.vertices])
    diagonal = float(np.linalg.norm(co.max(0) - co.min(0)))
    visibility = {o: o.hide_render for o in scene.objects}
    for obj in scene.objects:
        obj.hide_render = obj not in (high, low)
    baked = {}
    for kind in passes:
        image = bpy.data.images.new(f"{stem}_{low.name}_{kind}", size, size,
                                    is_data=kind == "normal")
        node = tree.nodes.new("ShaderNodeTexImage")
        node.image = image
        tree.nodes.active = node
        select_only([high, low], low)
        bpy.ops.object.bake(
            type="NORMAL" if kind == "normal" else "DIFFUSE",
            pass_filter=set() if kind == "normal" else {"COLOR"},
            use_selected_to_active=True, cage_extrusion=0.02 * diagonal,
            max_ray_distance=0.04 * diagonal, margin=8,
        )
        image.filepath_raw = os.path.join(folder, f"{image.name}.png")
        image.file_format = "PNG"
        image.save()
        image.pack()
        baked[kind] = node
    # Linked only after every pass, so a finished map never feeds the next bake.
    if "color" in baked:
        tree.links.new(baked["color"].outputs["Color"], bsdf.inputs["Base Color"])
    else:
        bsdf.inputs["Base Color"].default_value = source_material.diffuse_color
    if "normal" in baked:
        normal_map = tree.nodes.new("ShaderNodeNormalMap")
        tree.links.new(baked["normal"].outputs["Color"], normal_map.inputs["Color"])
        tree.links.new(normal_map.outputs["Normal"], bsdf.inputs["Normal"])
    for obj, hidden in visibility.items():
        obj.hide_render = hidden
    return [os.path.join(folder, f"{n.image.name}.png") for n in baked.values()]


def warnings_for(obj):
    material = obj.data.materials[0]
    tree = material.node_tree
    nodes = tree.nodes if tree else []
    if any(n.type == "TEX_IMAGE" for n in nodes):
        return []
    bsdf = next((n for n in nodes if n.type == "BSDF_PRINCIPLED"), None)
    if bsdf and bsdf.inputs["Base Color"].is_linked:
        return [f"material {material.name} is procedural and will not survive FBX; use --bake color"]
    return [f"material {material.name} has no image texture; a flat color may arrive grey in Roblox"]


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    cli = argparse.ArgumentParser(prog="export_parts.py")
    cli.add_argument("--out", required=True)
    cli.add_argument("--parts")
    cli.add_argument("--target", type=int, default=15000)
    cli.add_argument("--bake", default="")
    cli.add_argument("--bake-parts", default="")
    cli.add_argument("--size", type=int, default=1024)
    cli.add_argument("--json", action="store_true")
    args = cli.parse_args(argv)

    passes = [p for p in args.bake.split(",") if p]
    if set(passes) - {"normal", "color"}:
        cli.error("--bake takes normal, color or normal,color")
    out = os.path.abspath(args.out)
    folder, stem = os.path.dirname(out), os.path.splitext(os.path.basename(out))[0]
    os.makedirs(folder, exist_ok=True)

    scene = bpy.context.scene
    assets = {o.name: o for o in scene.objects if is_asset(o)}
    if args.parts:
        with open(args.parts) as handle:
            plan = json.load(handle)
    else:
        plan = {name: {"objects": [name]} for name in assets}
    if not plan:
        sys.exit("export_parts: no asset objects (mesh/text/curve not named _*)")
    used = [name for part in plan.values() for name in part["objects"]]
    missing = sorted(set(used) - assets.keys())
    unassigned = sorted(assets.keys() - set(used))
    if missing or unassigned or len(used) != len(set(used)):
        sys.exit(f"export_parts: every asset object goes in exactly one part; "
                 f"missing={missing} unassigned={unassigned}")
    baking = set(filter(None, args.bake_parts.split(","))) or set(plan)
    if baking - plan.keys():
        cli.error(f"--bake-parts names unknown parts: {sorted(baking - plan.keys())}")

    depsgraph = bpy.context.evaluated_depsgraph_get()
    highs = {name: join_evaluated(f"_high_{name}", [assets[n] for n in part["objects"]], depsgraph)
             for name, part in plan.items()}
    # Free the source names so the exported objects can take the part names.
    for obj in assets.values():
        obj.hide_render = True
        obj.name = f"_source_{obj.name}"

    report, exported, errors = [], [], []
    for name, part in plan.items():
        high = highs[name]
        low = new_object(name, high.data.copy())
        bake_requested = bool(passes) and name in baking
        # A color bake merges the part's materials into one texture, so it needs no split.
        pieces = [low] if bake_requested and "color" in passes else split_by_material(low)
        bake_this = bake_requested and len(pieces) == 1
        target = min(part.get("target", args.target), HARD_LIMIT)
        source_tris = triangles(high.data)
        for obj in pieces:
            triangulate(obj.data)
            before = triangles(obj.data)
            share = before / max(source_tris, 1)
            if not part.get("protect"):
                decimate(obj, max(int(target * share), 4))
            entry = {"part": obj.name, "source_tris": before, "tris": triangles(obj.data),
                     "protected": bool(part.get("protect")), "maps": [], "warnings": []}
            if len(pieces) == 1:
                entry["deviation_pct"] = round(100 * deviation(high, obj), 2)
                if entry["deviation_pct"] > 1:
                    entry["warnings"].append("surface moved over 1% of the part's size; look at it")
            if entry["tris"] > HARD_LIMIT:
                errors.append(f"{obj.name}: {entry['tris']} triangles, over {HARD_LIMIT}; "
                              + ("split this protected part" if entry["protected"]
                                 else "split it or lower its target"))
            elif bake_this:
                entry["maps"] = bake(high, obj, passes, min(args.size, 1024), folder,
                                     re.sub(r"\W+", "_", stem))
            if bake_requested and not bake_this:
                entry["warnings"].append("not baked: the part has several materials; add color to --bake")
            entry["warnings"] += warnings_for(obj)
            report.append(entry)
            exported.append(obj)

    if not errors:
        select_only(exported, exported[0])
        bpy.ops.export_scene.fbx(
            filepath=out, use_selection=True, object_types={"MESH"}, path_mode="COPY",
            embed_textures=True, apply_scale_options="FBX_SCALE_UNITS",
            axis_forward="Z", axis_up="Y", bake_anim=False,
        )
        for obj in list(bpy.data.objects):
            if obj not in exported:
                bpy.data.objects.remove(obj)
        bpy.ops.wm.save_as_mainfile(filepath=os.path.join(folder, f"{stem}.export.blend"),
                                    copy=True)

    result = {"ok": not errors, "fbx": None if errors else out,
              "total_tris": sum(e["tris"] for e in report), "parts": report, "errors": errors}
    if args.json:
        print(json.dumps(result, indent=1))
    else:
        for e in report:
            moved = f"  moved {e['deviation_pct']}%" if "deviation_pct" in e else ""
            print(f"{e['part']}: {e['source_tris']} -> {e['tris']} triangles{moved}")
            for line in e["warnings"]:
                print(f"  warning: {line}")
        for line in errors:
            print(f"ERROR {line}")
        print(f"Saved {out}" if not errors else "No FBX written")
    sys.stdout.flush()
    sys.exit(0 if not errors else 1)


if __name__ == "__main__":
    main()
