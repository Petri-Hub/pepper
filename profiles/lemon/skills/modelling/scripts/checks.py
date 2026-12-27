"""Numeric checks for a Blender asset. Tested on 5.3.1 only; verify on the sandbox's Blender.

    blender -b model.blend --python-exit-code 1 --python checks.py -- \
        --checks 2,3,11 --json [--spec spec.json] [--camera Cam] [--max-tris 20000] \
        [--image render.png ...] [--high high.blend] [--fbx asset.fbx]

Exit code: 0 when nothing failed, 1 when a check failed or raised. A check without the input it
needs is reported as "skip" with the input it wants.

Asset objects are the renderable mesh, text and curve objects whose name does not start with "_".
Name the floor, scale reference and other helpers "_Something". Distances are in Blender units,
with 1 unit = 1 stud.

spec.json, every key optional:
    {"floor": 0, "grounded": ["Foot_L"], "tol": {"ground": 0.02},
     "size": {"Torso": [2, 1, 3]},                  # check 1
     "parents": {"Arm_L": "Torso"},                 # check 4 (also allowed in 5)
     "allowed": [["Sign", "Pole"]],                 # check 5
     "islands": {"Teeth": 12}, "open": ["Cloth"],   # checks 6, 15
     "symmetric": ["Torso"],                        # check 8
     "landmarks": [{"from": "lm_head", "to": "lm_nose", "axis": "-y"}],  # 9: objects or [x,y,z]
     "ratios": [{"a": "Head", "b": "*", "axis": "z", "min": 0.1, "max": 0.2}],  # 10: "*" = asset
     "must_see": ["SignText"],                      # check 12
     "text": {"SignText": "SignPanel"},             # check 13
     "max_tris": {"Torso": 15000}}                  # check 14
"""

import argparse
import json
import math
import sys

import bmesh
import bpy
import numpy as np
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree

TOL = {"ground": 0.02, "under": 0.04, "attach": 0.01, "stray": 0.04}
AXES = {"x": 0, "y": 1, "z": 2}


class Skip(Exception):
    pass


def is_asset(obj):
    return (obj.type in {"MESH", "FONT", "CURVE"} and not obj.hide_render
            and not obj.name.startswith("_"))


class Part:
    """One object, evaluated with modifiers, in world space."""

    def __init__(self, obj, depsgraph):
        self.obj, self.name = obj, obj.name
        evaluated = obj.evaluated_get(depsgraph)
        mesh = evaluated.to_mesh()
        try:
            self.bm = bmesh.new()
            if mesh is not None:
                self.bm.from_mesh(mesh)
                mesh.calc_loop_triangles()
                self.tris = len(mesh.loop_triangles)
            else:
                self.tris = 0
        finally:
            evaluated.to_mesh_clear()
        self.bm.transform(obj.matrix_world)
        self.bm.verts.ensure_lookup_table()
        self.bm.faces.ensure_lookup_table()
        self.co = np.array([v.co for v in self.bm.verts], dtype=float).reshape(-1, 3)
        self._bvh = None

    @property
    def bvh(self):
        if self._bvh is None:
            self._bvh = BVHTree.FromBMesh(self.bm)
        return self._bvh

    def contains(self, point):
        direction = Vector((0.5377, 0.6811, 0.4973)).normalized()
        origin, hits = Vector(point), 0
        while hits < 256:
            location = self.bvh.ray_cast(origin, direction)[0]
            if location is None:
                break
            hits += 1
            origin = location + direction * 1e-5
        return hits % 2 == 1

    def islands(self):
        seen, out = set(), []
        for start in self.bm.verts:
            if start.index in seen:
                continue
            group, stack = [], [start]
            seen.add(start.index)
            while stack:
                vert = stack.pop()
                group.append(vert.index)
                for edge in vert.link_edges:
                    other = edge.other_vert(vert)
                    if other.index not in seen:
                        seen.add(other.index)
                        stack.append(other)
            out.append(self.co[group])
        return out


class Checks:
    def __init__(self, args, spec):
        self.args, self.spec = args, spec
        self.tol = {**TOL, **spec.get("tol", {})}
        self.floor = spec.get("floor", 0.0)
        bpy.context.view_layer.update()
        self.dg = bpy.context.evaluated_depsgraph_get()
        self.parts = {o.name: Part(o, self.dg)
                      for o in bpy.context.scene.objects if is_asset(o)}
        if not self.parts:
            raise SystemExit("checks: no asset objects (mesh/text/curve not named _*)")
        all_co = np.vstack([p.co for p in self.parts.values() if len(p.co)])
        self.lo, self.hi = all_co.min(0), all_co.max(0)

    def need(self, key):
        value = self.spec.get(key)
        if not value:
            raise Skip(f'needs "{key}" in --spec')
        return value

    def part(self, name):
        if name not in self.parts:
            raise ValueError(f'spec names "{name}", which is not an asset object')
        return self.parts[name]

    def meshes(self):
        return [p for p in self.parts.values() if p.obj.type == "MESH"]

    def c01_bbox_vs_spec(self):
        bad = []
        for name, want in self.need("size").items():
            co = self.part(name).co
            got = co.max(0) - co.min(0)
            for axis, g, w in zip("xyz", got, want):
                if abs(g - w) > 0.10 * abs(w):
                    bad.append(f"{name}: {axis} is {g:.3f}, spec {w}")
        return bad

    def c02_ground_contact(self):
        grounded = self.spec.get("grounded")
        lows = ({n: self.part(n).co[:, 2].min() for n in grounded} if grounded
                else {"asset": self.lo[2]})
        return [f"{n}: lowest point {z - self.floor:+.3f} from the floor"
                for n, z in lows.items() if abs(z - self.floor) > self.tol["ground"]]

    def c03_under_floor(self):
        return [f"{p.name}: {self.floor - p.co[:, 2].min():.3f} below the floor"
                for p in self.parts.values()
                if len(p.co) and p.co[:, 2].min() < self.floor - self.tol["under"]]

    def c04_attached_to_parent(self):
        bad = []
        for child_name, parent_name in self.need("parents").items():
            child, parent = self.part(child_name), self.part(parent_name)
            if child.bvh.overlap(parent.bvh):
                continue
            gap = min(parent.bvh.find_nearest(Vector(p))[3] for p in child.co)
            if gap > self.tol["attach"] and not parent.contains(child.co[0]):
                bad.append(f"{child_name}: {gap:.3f} away from {parent_name}")
        return bad

    def c05_interpenetration(self):
        allowed = {frozenset(pair) for pair in self.spec.get("allowed", [])}
        allowed |= {frozenset(kv) for kv in self.spec.get("parents", {}).items()}
        names, bad = sorted(self.parts), []
        for i, a in enumerate(names):
            for b in names[i + 1:]:
                pa, pb = self.parts[a], self.parts[b]
                if frozenset((a, b)) in allowed or not len(pa.co) or not len(pb.co):
                    continue
                if (pa.co.min(0) > pb.co.max(0)).any() or (pb.co.min(0) > pa.co.max(0)).any():
                    continue
                hits = len(pa.bvh.overlap(pb.bvh))
                if hits:
                    bad.append(f"{a} x {b}: {hits} intersecting face pairs")
                elif pb.contains(pa.co[0]):
                    bad.append(f"{a} is completely inside {b}")
                elif pa.contains(pb.co[0]):
                    bad.append(f"{b} is completely inside {a}")
        return bad

    def c06_islands(self):
        expected, bad = self.spec.get("islands", {}), []
        for p in self.meshes():
            count, want = len(p.islands()), expected.get(p.name, 1)
            if count != want:
                bad.append(f"{p.name}: {count} disconnected islands, expected {want}")
        return bad

    def c07_stray_parts(self):
        boxes = [(p.name, isl.min(0) - self.tol["stray"], isl.max(0) + self.tol["stray"])
                 for p in self.parts.values() for isl in p.islands()]
        if len(boxes) < 2:
            return []
        lo = np.array([b[1] for b in boxes])
        hi = np.array([b[2] for b in boxes])
        bad = []
        for i, (name, a, b) in enumerate(boxes):
            touching = ((lo <= b).all(1) & (hi >= a).all(1)).sum() - 1
            if touching == 0:
                centre = ", ".join(f"{v:.2f}" for v in (a + b) / 2)
                bad.append(f"{name}: an island at ({centre}) touches nothing")
        return bad

    def c08_symmetry(self):
        bad = []
        for name in self.need("symmetric"):
            co = self.part(name).co
            tree = KDTree(len(co))
            for i, p in enumerate(co):
                tree.insert(p, i)
            tree.balance()
            worst = max(tree.find((-p[0], p[1], p[2]))[2] for p in co)
            error = worst / max(np.linalg.norm(co.max(0) - co.min(0)), 1e-9)
            if error > 0.005:
                bad.append(f"{name}: mirror error {error:.2%} of its diagonal")
        return bad

    def c09_landmarks(self):
        def point(ref):
            if isinstance(ref, str):
                return bpy.data.objects[ref].matrix_world.translation.copy()
            return Vector(ref)

        bad = []
        for lm in self.need("landmarks"):
            delta = point(lm["to"]) - point(lm["from"])
            sign, axis = lm["axis"][0], lm["axis"][-1]
            value = delta[AXES[axis]] * (-1 if sign == "-" else 1)
            if value <= 0:
                bad.append(f'{lm["from"]} -> {lm["to"]} should point {lm["axis"]}, '
                           f"got ({delta.x:.2f}, {delta.y:.2f}, {delta.z:.2f})")
        return bad

    def c10_ratios(self):
        def extent(name, axis):
            if name == "*":
                return self.hi[axis] - self.lo[axis]
            co = self.part(name).co
            return co[:, axis].max() - co[:, axis].min()

        bad = []
        for r in self.need("ratios"):
            axis = AXES[r.get("axis", "z")]
            axis_b = AXES[r.get("axis_b", r.get("axis", "z"))]
            value = extent(r["a"], axis) / max(extent(r["b"], axis_b), 1e-9)
            if not r["min"] <= value <= r["max"]:
                bad.append(f'{r["a"]}/{r["b"]}: {value:.3f}, expected {r["min"]} to {r["max"]}')
        return bad

    def camera(self):
        scene = bpy.context.scene
        cam = bpy.data.objects.get(self.args.camera) if self.args.camera else scene.camera
        if cam is None:
            raise Skip("needs a scene camera or --camera NAME")
        return cam

    def c11_camera_framing(self):
        cam, scene = self.camera(), bpy.context.scene
        corners = [Vector((x, y, z)) for x in (self.lo[0], self.hi[0])
                   for y in (self.lo[1], self.hi[1]) for z in (self.lo[2], self.hi[2])]
        uv = [world_to_camera_view(scene, cam, c) for c in corners]
        xs, ys = [p.x for p in uv], [p.y for p in uv]
        bad = []
        if min(p.z for p in uv) <= 0:
            return [f"{cam.name}: part of the asset is behind the camera"]
        if min(xs + ys) < 0.06 or max(xs + ys) > 0.94:
            bad.append(f"{cam.name}: asset spans x {min(xs):.2f}-{max(xs):.2f}, "
                       f"y {min(ys):.2f}-{max(ys):.2f}; keep it inside 0.06-0.94")
        fill = max(max(xs) - min(xs), max(ys) - min(ys))
        if fill < 0.40:
            bad.append(f"{cam.name}: asset fills {fill:.0%} of the frame, need 40%")
        return bad

    def c12_occlusion(self):
        cam, scene = self.camera(), bpy.context.scene
        eye, bad = cam.matrix_world.translation, []
        for name in self.need("must_see"):
            faces = [f.calc_center_median() for f in self.part(name).bm.faces
                     if f.normal.dot(eye - f.calc_center_median()) > 0]
            if not faces:
                bad.append(f"{name}: no face points at {cam.name}")
                continue
            samples = faces[::max(1, len(faces) // 25)][:25]
            seen = 0
            for p in samples:
                hit, _, _, _, obj, _ = scene.ray_cast(self.dg, eye, (p - eye).normalized())
                seen += bool(hit and obj and obj.original.name == name)
            if seen / len(samples) < 0.70:
                bad.append(f"{name}: only {seen / len(samples):.0%} visible from {cam.name}")
        return bad

    def c13_text_fits(self):
        bad = []
        for text_name, panel_name in self.need("text").items():
            text, panel = self.part(text_name), self.part(panel_name)
            inverse = panel.obj.matrix_world.inverted()

            def local(co):
                pts = np.array([inverse @ Vector(p) for p in co])
                return pts.min(0), pts.max(0)

            (tlo, thi), (plo, phi) = local(text.co), local(panel.co)
            for axis in np.argsort(phi - plo)[1:]:
                ratio = (thi - tlo)[axis] / max((phi - plo)[axis], 1e-9)
                outside = tlo[axis] < plo[axis] or thi[axis] > phi[axis]
                if ratio > 0.92 or outside:
                    state = "hangs off" if outside else f"takes {ratio:.0%} of"
                    bad.append(f"{text_name}: {state} {panel_name} on local {'xyz'[axis]}")
        return bad

    def c14_triangles(self):
        budgets, bad = self.spec.get("max_tris", {}), []
        for p in self.parts.values():
            limit = min(budgets.get(p.name, self.args.max_tris), 20000)
            if p.tris > limit:
                bad.append(f"{p.name}: {p.tris} triangles, limit {limit}")
        return bad

    def c15_non_manifold(self):
        bad, skip = [], set(self.spec.get("open", []))
        for p in self.meshes():
            count = sum(1 for e in p.bm.edges if not e.is_manifold)
            if count and p.name not in skip:
                bad.append(f"{p.name}: {count} non-manifold edges")
        return bad

    def c16_flipped_normals(self):
        bad = []
        for p in self.meshes():
            if p.bm.faces and all(e.is_manifold for e in p.bm.edges):
                if p.bm.calc_volume(signed=True) < 0:
                    bad.append(f"{p.name}: normals point inward")
                elif any(not e.is_contiguous for e in p.bm.edges):
                    bad.append(f"{p.name}: some faces are wound against their neighbours")
        return bad

    def c17_degenerate_faces(self):
        bad = []
        for p in self.meshes():
            count = sum(1 for f in p.bm.faces if f.calc_area() < 1e-10)
            if count:
                bad.append(f"{p.name}: {count} zero-area faces")
        return bad

    def c18_runaway(self):
        bad = []
        for p in self.parts.values():
            if not np.isfinite(p.co).all():
                bad.append(f"{p.name}: NaN or infinite coordinates")
            elif len(p.co) and np.abs(p.co).max() > 10000:
                bad.append(f"{p.name}: a vertex is {np.abs(p.co).max():.0f} units from the origin")
        return bad

    def c19_ngons(self):
        bad = []
        for p in self.meshes():
            count = sum(1 for f in p.bm.faces if len(f.verts) > 4)
            if count:
                bad.append(f"{p.name}: {count} n-gons")
        return bad

    def c20_transforms(self):
        bad = []
        for p in self.parts.values():
            scale = p.obj.scale
            if p.obj.matrix_world.determinant() < 0:
                bad.append(f"{p.name}: mirrored by its transform (negative determinant)")
            elif any(not math.isclose(s, 1, abs_tol=1e-4) for s in scale):
                bad.append(f"{p.name}: unapplied scale {tuple(round(s, 3) for s in scale)}")
        return bad

    def c21_uvs_materials(self):
        bad, paths = [], {}
        for p in self.meshes():
            mats = [s.material for s in p.obj.material_slots if s.material]
            if len(mats) != 1:
                bad.append(f"{p.name}: {len(mats)} materials, an export object needs 1")
            images = [n.image for m in mats if m.node_tree for n in m.node_tree.nodes
                      if n.type == "TEX_IMAGE" and n.image]
            if images and not p.obj.data.uv_layers:
                bad.append(f"{p.name}: image texture without UVs")
            for image in images:
                path = bpy.path.abspath(image.filepath)
                if not path:
                    bad.append(f"{p.name}: image {image.name} has no file path")
                elif paths.setdefault(path, image.name) != image.name:
                    bad.append(f"{p.name}: {image.name} and {paths[path]} share the path {path}")
        return bad

    def c22_decimation_damage(self):
        if not self.args.high:
            raise Skip("needs --high high.blend with objects of the same names")
        with bpy.data.libraries.load(self.args.high, link=False) as (src, dst):
            dst.objects = [n for n in src.objects if n in self.parts]
        loaded = [o for o in dst.objects if o is not None and o.type == "MESH"]
        if not loaded:
            raise ValueError("no object in --high has the name of an asset mesh")
        bad = []
        for obj in loaded:
            name = obj.name if obj.name in self.parts else obj.name.rsplit(".", 1)[0]
            low = self.parts[name]
            matrix = obj.matrix_basis
            verts = obj.data.vertices
            step = max(1, len(verts) // 5000)
            worst = max(low.bvh.find_nearest(matrix @ verts[i].co)[3]
                        for i in range(0, len(verts), step))
            error = worst / max(np.linalg.norm(low.co.max(0) - low.co.min(0)), 1e-9)
            if error > 0.01:
                bad.append(f"{name}: surface moved {error:.2%} of its diagonal")
            bpy.data.objects.remove(obj)
        return bad

    def c23_bake_not_empty(self):
        images = set()
        for p in self.meshes():
            for slot in p.obj.material_slots:
                tree = slot.material.node_tree if slot.material else None
                for node in tree.nodes if tree else []:
                    if node.type != "NORMAL_MAP":
                        continue
                    for link in node.inputs["Color"].links:
                        if link.from_node.type == "TEX_IMAGE" and link.from_node.image:
                            images.add(link.from_node.image)
        if not images:
            raise Skip("needs a material with a baked normal map")
        bad = []
        for image in images:
            path = bpy.path.abspath(image.filepath)
            fresh = bpy.data.images.load(path, check_existing=False)
            pixels = np.array(fresh.pixels[:]).reshape(-1, 4)[:, :3]
            if pixels.std(0).max() < 0.002:
                bad.append(f"{image.name}: the normal map is one flat color")
            bpy.data.images.remove(fresh)
        return bad

    def c24_fbx_round_trip(self):
        if not self.args.fbx:
            raise Skip("needs --fbx asset.fbx exported from this file")
        before = {p.name: (p.tris, len([s for s in p.obj.material_slots if s.material]))
                  for p in self.parts.values()}
        size = self.hi - self.lo
        # Destructive, which is why it runs last: the scene is replaced by the imported FBX.
        bpy.ops.wm.read_factory_settings(use_empty=True)
        bpy.ops.import_scene.fbx(filepath=self.args.fbx)
        bpy.context.view_layer.update()
        dg = bpy.context.evaluated_depsgraph_get()
        after = {o.name: Part(o, dg) for o in bpy.context.scene.objects if o.type == "MESH"}
        bad = [f"{n}: missing from the FBX" for n in before.keys() - after.keys()]
        bad += [f"{n}: in the FBX but not an asset object" for n in after.keys() - before.keys()]
        for name in before.keys() & after.keys():
            tris, mats = before[name]
            got = after[name]
            got_mats = len([s for s in got.obj.material_slots if s.material])
            if got.tris != tris:
                bad.append(f"{name}: {tris} triangles before export, {got.tris} after")
            if got_mats != mats:
                bad.append(f"{name}: {mats} materials before export, {got_mats} after")
        if after:
            co = np.vstack([p.co for p in after.values()])
            got_size = co.max(0) - co.min(0)
            if (np.abs(got_size - size) > 0.02 * np.maximum(size, 1e-6)).any():
                bad.append(f"asset size {np.round(size, 3).tolist()} before export, "
                           f"{np.round(got_size, 3).tolist()} after")
        return bad

    def c25_render_not_blank(self):
        if not self.args.image:
            raise Skip("needs --image render.png")
        bad = []
        for path in self.args.image:
            image = bpy.data.images.load(path, check_existing=False)
            rgb = np.array(image.pixels[:]).reshape(-1, image.channels)[:, :3]
            luma = rgb.mean(1)
            if luma.mean() < 0.03 or luma.mean() > 0.9 or luma.std() < 0.02:
                bad.append(f"{path}: mean {luma.mean():.3f}, std {luma.std():.3f} "
                           "(blank, black or blown out)")
            bpy.data.images.remove(image)
        return bad


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    cli = argparse.ArgumentParser(prog="checks.py")
    cli.add_argument("--checks", default=",".join(map(str, range(1, 26))))
    cli.add_argument("--json", action="store_true")
    cli.add_argument("--spec")
    cli.add_argument("--camera")
    cli.add_argument("--max-tris", type=int, default=20000)
    cli.add_argument("--image", action="append")
    cli.add_argument("--high")
    cli.add_argument("--fbx")
    args = cli.parse_args(argv)

    spec = {}
    if args.spec:
        with open(args.spec) as handle:
            spec = json.load(handle)
    checks = Checks(args, spec)
    methods = {int(name[1:3]): name for name in dir(Checks)
               if name[0] == "c" and name[1:3].isdigit()}
    wanted = {int(n) for n in args.checks.split(",")}
    unknown = wanted - methods.keys()
    if unknown:
        cli.error(f"unknown checks: {sorted(unknown)}")

    report = []
    for number in sorted(wanted, key=lambda n: (n == 24, n)):
        name = methods[number]
        entry = {"id": number, "name": name[4:], "status": "pass", "details": []}
        try:
            entry["details"] = getattr(checks, name)()
            if entry["details"]:
                entry["status"] = "fail"
        except Skip as reason:
            entry.update(status="skip", details=[str(reason)])
        except Exception as error:
            entry.update(status="error", details=[f"{type(error).__name__}: {error}"])
        report.append(entry)

    ok = not any(e["status"] in ("fail", "error") for e in report)
    if args.json:
        print(json.dumps({"ok": ok, "checks": report}, indent=1))
    else:
        for e in report:
            print(f'{e["status"].upper():5} {e["id"]:2} {e["name"]}')
            for line in e["details"]:
                print(f"         {line}")
        print("CHECKS OK" if ok else "CHECKS FAILED")
    sys.stdout.flush()
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
