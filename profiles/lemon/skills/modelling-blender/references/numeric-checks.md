# Numeric checks

`scripts/checks.py` runs the 25 checks below on a `.blend`. Tested on Blender 5.3.1 only: if one errors on your Blender, read the message, and report a check you could not run as not run.

```sh
blender -b model.blend --python-exit-code 1 \
  --python ~/.hermes/skills/modelling-blender/scripts/checks.py -- \
  --checks 1,2,4,5,7 --spec spec.json --json
```

It exits 1 when a check fails or errors. A check missing its input reports `skip` and names the input; a skip is not a pass. It looks at renderable mesh, text and curve objects whose name doesn't start with `_`. The top of the script lists every `spec.json` key with an example. Default tolerances assume 1 unit = 1 stud and can be changed under `"tol"`.

| # | Check | Needs | Fails when | Usual fix |
|---|---|---|---|---|
| 1 | Part size | `size` | an axis is over 10% off the spec | change the constant, don't scale the object |
| 2 | Ground contact | `grounded`, or uses the whole asset | lowest point is over 0.02 from the floor | move the part by the reported amount |
| 3 | Nothing under the floor | | a part goes 0.04 below it | move it up |
| 4 | Attached to parent | `parents` | a child is over 0.01 away from its parent | start the child's curve inside the parent |
| 5 | Interpenetration | `allowed` for wanted overlaps | two undeclared parts intersect or one is inside the other, touching included | move one, or declare the pair if it is wanted |
| 6 | Islands | `islands` when not 1 | an object has more or fewer disconnected pieces than expected | loft it as one surface, or declare the count |
| 7 | Stray pieces | | a piece touches nothing else | attach it or delete it |
| 8 | Symmetry | `symmetric` | mirror error over 0.5% of the part | mirror the vertex array and reverse the faces |
| 9 | Orientation | `landmarks` | nose, toes or left hand point the wrong way | fix the sign of the axis in code |
| 10 | Proportions | `ratios` | a ratio is outside its range | change the radius profile or control points |
| 11 | Framing | a camera (`--camera`) | the asset leaves 6-94% of the frame or fills under 40%. Not for closeup cameras | fit the camera to the bounding box |
| 12 | Hidden parts | `must_see`, a camera | under 70% of the part is visible | move the camera or the occluder |
| 13 | Text on its panel | `text` | text takes over 92% of the panel or hangs off it | size the text from its `dimensions` |
| 14 | Triangles | `max_tris` or `--max-tris` | a part is over its budget; always over 20,000 | fewer sides or rings, or split the part |
| 15 | Non-manifold edges | `open` for intended sheets | a closed part has open edges | cap the tubes, `remove_doubles` |
| 16 | Flipped normals | | a closed part faces inward or has mixed winding | `bmesh.ops.recalc_face_normals` |
| 17 | Zero-area faces | | any | merge the collapsed vertices |
| 18 | Runaway geometry | | NaN, or a vertex far from the origin | look for a division by zero in a frame or normal |
| 19 | N-gons | | any face has over 4 sides | triangulate the caps before export |
| 20 | Transforms | | scale isn't 1, or the object is mirrored by a negative scale | bake the transform into the vertices |
| 21 | UVs and materials | | not exactly one material, image without UVs, two images on one path | split by material or bake |
| 22 | Decimation damage | `--high high.blend`, objects with the same names | the surface moved over 1% of the part's size | raise that part's target or split it |
| 23 | Bake not empty | a normal map wired into a material | the map is one flat color | check UVs and that the high mesh overlaps the low one |
| 24 | FBX round-trip | `--fbx asset.fbx` | names, triangles, materials or size change on reimport | run it on the `.export.blend` that `export_parts.py` saves next to the FBX |
| 25 | Render not blank | `--image render.png`, repeatable | black, blown out or one flat tone | check the camera, the lights and the world |

## When to run which

- **Every round:** the tier's list, without the checks whose input doesn't exist yet.
- **Blockout:** 1, 2, 3, 9, 10, 11 and 25 decide most of it.
- **Detail:** add 4, 5, 6, 7, 8, 12, 15, 16, 17.
- **Export:** 14, 19, 20, 21, then 22 and 23 when you decimated or baked, and 24 last.

The checks can't tell you whether the asset looks good, scary or like the reference. That stays with the render and the group.
