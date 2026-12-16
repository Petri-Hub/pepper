# What is hard, and what to do about it

Where a model like you tends to fail when writing `bpy`, with the technique that avoids it. Read the rows for the parts you are about to build. Sources and the full evidence are in the research folder this was condensed from (`lemon-rework/research/difficulty-map.md` on Petri's computer).

## By capability

| You are making | Difficulty | What goes wrong | Do this |
|---|---|---|---|
| Boxes, bevels, arrays | easy | Bevels and text multiply triangles without you noticing | A `box(name, size, bottom_center, mat)` helper that takes the bottom point, loops for arrays, bevels with 2 segments. Print evaluated triangles |
| Buildings, props with several volumes | medium | Each volume is fine; the sign ends up behind a column, text hangs off its panel, a pole jams into a roof | Layout table first: part, size, position, sits on. Size text from `text_obj.dimensions`. Run checks 5, 12, 13 |
| Arrows, decals, logos | medium | Several rotated strips never meet at one point | One 2D polygon, extruded. Or leave it out |
| Symmetric parts | easy, one trap | Negating an axis reverses face winding | Build one side, mirror the vertices, reverse every face's index order, then `recalc_face_normals` |
| Limbs and organic joints | very hard | One primitive per bone and a sphere per joint reads as a toy | One capped tube per whole limb, lofted along a spline with a radius profile. A joint is a bump in the radii. Start the child at least one radius inside its parent |
| Ribs, tendons, folds | hard | Tubes added on top of a body float or look like a cage | Displace the body's own vertices with a function of angle and height. A separate tube only if over half its radius is below the surface |
| Hands and fingers | very hard | Many small parts in nested frames; one wrong frame scrambles all of them | The simplest that serves: mitten, then 3-4 fused claws, then articulated. Articulated means one `finger(base, lengths, splay, curl)` function, one tube per finger, root buried in the palm, and a hand closeup every round |
| Eye sockets | very hard | A dark disk stuck on reads as goggles; a boolean leaves a jagged hole | Push head vertices inward with a smooth radial falloff, add a brow ridge, darker material inside, eyeball recessed below the rim. Check in a head closeup with a side light |
| Mouths | very hard | Floating rings, loose tongues, teeth pointing backwards | Closed: a displaced groove. Open (Herói only): separate head and jaw meshes rotated around one hinge point |
| Proportions from numbers | medium | Stated sizes come out right, unstated ratios drift | Turn the brief into numbers in `spec.json` before modelling and assert them every build (checks 1, 10) |
| Proportions from a photo | very hard | You can't read measurements off pixels, and critiquing against the photo can make it worse | Extract the ratios once, show them to the group for correction, compare silhouettes from the same camera. A recognizable product: store asset first |
| Rotations, left and right | hard | Composed Euler angles and sign errors, often invisible from the front | Place things by two points and derive the rotation with `Vector.to_track_quat`. Assert the sign of one landmark per part (check 9) |
| Ground contact, floating parts | hard to see | A small gap is under a pixel, and you will write "no floating parts" | Numbers only: checks 2, 4, 7 |
| Interpenetration | hard | A finger root in a palm is wanted, an arm through a thigh isn't, and a render hides both | Declare the wanted pairs, run check 5 on the rest. Fix by moving, not by scaling |
| Scale | easy, then medium in Roblox | The export arrives 100x off | One unit per stud, a `_Avatar` capsule 5 units tall in preview renders, the FBX settings from `blender-fbx.md` |
| Camera framing | medium | Hand-picked coordinates crop the asset, and one view hides defects | Compute the camera from the bounding box and verify with check 11. Render every view of the tier |
| Preview lighting | medium | Rounds spent on exposure, bloom and reflections | One neutral rig (grey world, key + fill) written once and not touched again. No mood lighting before the last Herói checkpoint |
| Procedural materials | easy to write, very hard to keep | Roblox imports none of the node graph, so the group approves a look that won't ship | Flat colors per part first. Bake to images and show a render with the export materials before calling it done |
| UVs and image textures | hard | Fragmented islands, texture links dropped on export | UVs analytically where the mesh is parametric (tube: u = angle, v = length). One material and one real file path per export object (check 21) |
| Export topology | medium, hard for lofts | Open tube ends and inverted winding look fine in Blender; Roblox culls backfaces and shows holes | Cap every tube. After each part: `remove_doubles`, `recalc_face_normals`. Checks 15, 16, 19. One render with backface culling on |
| Decimation and baking | hard | Collapse eats thin parts first; baking has a lot of state | Don't write it. Use `export_parts.py` from `modelling-roblox` |
| Long scripts | medium | A stale object or a random draw changes unrelated parts between runs | Empty scene every run, fixed seed, one function per part, targeted edits, keep the last good copy |
| Judging your own render | very hard | You wrote it, so you see what you meant to draw | Name the 3 worst defects before any verdict. Checks gate "done". Show the group the render, not a claim |
| Judging from a text description of a render | very hard | A caption drops gaps, overlaps, sides and proportions | Don't iterate on shape from a caption. Use the checks and the group's feedback, and ask closed questions about one closeup |

## Blender version traps

Your sandbox has a 4.x Blender and Modal renders on `bpy` 4.5. Code you remember may be from 2.8 or 5.x. Check `bpy.app.version` when an API call fails.

- Prefer `bpy.data` and `bmesh` over `bpy.ops`: operators depend on selection, mode and context.
- EEVEE is `BLENDER_EEVEE_NEXT` in 4.2-4.5 and `BLENDER_EEVEE` in 5.x.
- The compositor is `scene.node_tree` in 4.5 and `scene.compositing_node_group` in 5.x.
- Read socket names from the live node (`node.inputs.keys()`) instead of typing them from memory; Principled BSDF sockets changed in 4.0.
- `mesh.use_auto_smooth` no longer exists since 4.1. Set `polygon.use_smooth`.

## What worked in the best runs

The same model you run on produced its best creature and its best building by doing these:

- **A small geometry library before any anatomy:** splines, frames that don't twist, a tube function with a radius profile. Then the creature on top of it. The runs built from `primitive_*` calls came last.
- **Form by displacing a surface, not by adding objects.** Ribs and eye sockets are functions of the surface coordinates.
- **Anatomy as named points.** Shoulder, elbow, wrist, hip, knee, ankle as constants per side, so a pose fix is a number change.
- **Closeup cameras on the risky parts**, one each for head, hands, feet, or for the pumps, sign and door of a station.
- **Specific critiques.** Not "improve the eyes" but "the eye rims read as black goggles because the bowls are very dark and a white edge circles the opening; lower the rim contrast".
- **Measuring when a picture was ambiguous:** printing forearm length and fingertip height to get the fingers to the floor.
- **Staying on the approach** through many edits and tracebacks instead of restarting it.

One thing not to copy: they worked 10 to 30 minutes before looking at their first image. Render the blockout in the first few minutes.
