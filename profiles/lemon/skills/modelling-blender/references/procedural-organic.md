# Procedural organic modelling

How to build creatures, plants, rocks and other curved shapes so they read as one surface. Compute vertices with numpy, hand them to `from_pydata`, and make detail by moving those vertices. No `primitive_*` calls, no sphere per joint, no booleans.

Work in this order:

1. Name the anatomy as points: `SHOULDER_L = (0.9, 0, 3.6)`, `ELBOW_L`, `WRIST_L`, and so on.
2. Write one `build_<part>()` per part, each using the helpers below.
3. Get the silhouette right with radius profiles alone. Render it.
4. Add displacement (ribs, sockets, folds) only after the silhouette holds.
5. Give each risky part its own camera and look at it up close every round.

The skeletons use `bpy.data` and `bmesh`, which are the same across Blender 4.x. Copy them into `model.py` and adapt them.

## Arrays to an object

```python
import bpy, bmesh
import numpy as np

def make_mesh(name, verts, faces, material=None):
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata([tuple(map(float, v)) for v in verts], [], [tuple(f) for f in faces])
    bm = bmesh.new()
    bm.from_mesh(mesh)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(mesh)
    bm.free()
    for polygon in mesh.polygons:
        polygon.use_smooth = True
    if material:
        mesh.materials.append(material)
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.scene.collection.objects.link(obj)
    return obj
```

## A spine with frames that don't twist

Parallel transport: each ring's frame is the previous one, turned only as much as the curve turns.

```python
def spine(points, n=32):
    """Smooth polyline through the control points (Catmull-Rom), root first."""
    p = np.asarray(points, float)
    p = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]])
    out = []
    for t in np.linspace(0, len(p) - 3 - 1e-9, n):
        i, u = int(t), t - int(t)
        a, b, c, d = p[i:i + 4]
        out.append(0.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u**2
                          + (3 * b - a - 3 * c + d) * u**3))
    return np.array(out)

def parallel_frames(path):
    t = np.gradient(path, axis=0)
    t /= np.linalg.norm(t, axis=1, keepdims=True)
    n = np.zeros_like(t)
    ref = np.array([1.0, 0, 0]) if abs(t[0][0]) < 0.9 else np.array([0, 1.0, 0])
    for i in range(len(path)):
        ref = ref - t[i] * np.dot(ref, t[i])
        ref /= np.linalg.norm(ref)
        n[i] = ref
    return n, np.cross(t, n)
```

## A tube with a radius profile

One call per whole limb, neck, tail, finger or branch. A knee is a bump in `radii`.

```python
def tube(name, points, radii, sides=16, rings=48, squash=1.0, material=None):
    """radii: any number of values, spread evenly from root to tip. squash < 1 flattens it."""
    path = spine(points, rings)
    n, b = parallel_frames(path)
    r = np.interp(np.linspace(0, 1, rings), np.linspace(0, 1, len(radii)), radii)
    a = np.linspace(0, 2 * np.pi, sides, endpoint=False)
    ring = (np.cos(a)[None, :, None] * n[:, None] + squash * np.sin(a)[None, :, None] * b[:, None])
    verts = (path[:, None] + r[:, None, None] * ring).reshape(-1, 3).tolist()
    faces = []
    for i in range(rings - 1):
        for j in range(sides):
            k = (j + 1) % sides
            faces.append((i * sides + j, i * sides + k, (i + 1) * sides + k, (i + 1) * sides + j))
    for centre, start in ((path[0], 0), (path[-1], (rings - 1) * sides)):   # triangle-fan caps
        hub = len(verts)
        verts.append(centre)
        faces += [(hub, start + j, start + (j + 1) % sides) for j in range(sides)]
    return make_mesh(name, verts, faces, material)

# Root point sits inside the torso, so the shoulder has no seam.
# arm = tube("Arm_L", [(0.6, 0, 3.6), (1.3, 0, 3.0), (1.6, -0.2, 2.1), (1.7, -0.5, 1.3)],
#            radii=[0.34, 0.25, 0.20, 0.23, 0.14])
```

## Detail by displacement

Move the surface's own vertices along their normals. Positive `amount` raises, negative pushes in. The part needs enough vertices where the detail goes: raise `rings` and `sides` first.

```python
def displace(obj, fn):
    """fn(co) gets an (N,3) array of positions and returns (N,) distances along the normal."""
    mesh = obj.data
    co = np.empty(len(mesh.vertices) * 3)
    mesh.vertices.foreach_get("co", co)
    co = co.reshape(-1, 3)
    normal = np.array([v.normal for v in mesh.vertices])
    amount = fn(co)
    assert np.abs(amount).max() > 0, f"{obj.name}: the displacement touched no vertex"
    mesh.vertices.foreach_set("co", (co + normal * amount[:, None]).ravel())
    mesh.update()

def bump(center, radius, amount):
    """A dent or a lump: eye socket, brow, cheekbone, knuckle."""
    def fn(co):
        d = np.linalg.norm(co - np.asarray(center), axis=1) / radius
        return amount * np.clip(1 - d * d, 0, 1) ** 2
    return fn

def ribs(z0, z1, count, depth):
    """Horizontal ridges on the front of a torso, fading out at both ends."""
    def fn(co):
        u = (co[:, 2] - z0) / (z1 - z0)
        band = np.sin(np.clip(u, 0, 1) * np.pi) * (co[:, 1] < 0)
        return depth * band * np.sin(u * count * 2 * np.pi)
    return fn

# displace(head, bump((0.22, -0.55, 6.1), 0.16, -0.11))   # left eye socket
# displace(torso, ribs(2.6, 3.7, count=6, depth=0.04))
```

## One function per part, one closeup per risky part

```python
import os
from mathutils import Vector

def closeup(name, target, distance, direction=(0.6, -1.0, 0.25)):
    """A camera that looks at one part, for debug renders of the head, a hand or the feet."""
    camera = bpy.data.objects.new(name, bpy.data.cameras.new(name))
    bpy.context.scene.collection.objects.link(camera)
    camera.location = Vector(target) + Vector(direction).normalized() * distance
    camera.rotation_euler = (Vector(target) - camera.location).to_track_quat("-Z", "Y").to_euler()
    return camera

PARTS = {"torso": build_torso, "head": build_head, "arms": build_arms, "legs": build_legs}
only = os.environ.get("ONLY")
for key, build in PARTS.items():
    if not only or key == only:
        build()

closeup("Cam_head", target=(0, -0.3, 6.0), distance=3.0)
closeup("Cam_hand", target=(1.7, -0.5, 1.2), distance=2.2)
```

## Traps

- **Normals point the wrong way** after mirroring or a hand-written cap. `make_mesh` recalculates them; check 16 confirms.
- **Detail is invisible** because a direction vector has the wrong sign and the part points into the body. Render the closeup before tuning anything else.
- **The limb floats** because its root ring starts on the parent's surface. Move the first control point inside, and run check 4.
- **Separate tubes for ribs or veins** read as a cage. Displace instead.
