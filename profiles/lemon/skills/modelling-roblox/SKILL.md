---
name: modelling-roblox
description: Use when a 3D model is exported or goes into the game.
---

# Export a model for Roblox and bring it into the game

Load this at the export checkpoint of a Padrão or Herói model, or whenever the group wants an asset in the game. `modelling` sets the tier and its triangle budgets.

## Split, decimate, export

Roblox takes at most 20,000 triangles per mesh, after modifiers. Aim under 15,000 per part. Don't write the decimate or bake code: run the script.

1. Decide the parts: by body region for a creature (head, jaw, torso, each arm, each leg, hands), by function for a prop. Write them in `parts.json`, each with its objects and, when needed, a `target` or `"protect": true` for thin parts that collapse badly (fingers, ribs, railings).
2. Export. Add `--bake` for the parts that need it: `normal` where decimating lost visible detail, `color` wherever the look comes from procedural shaders, since those don't survive FBX. Maps are 1024 px at most.

   ```sh
   blender -b model.blend --python-exit-code 1 \
     --python ~/.hermes/skills/modelling-roblox/scripts/export_parts.py -- \
     --out "$PWD/export/asset.fbx" --parts parts.json \
     --bake normal,color --bake-parts Head,Torso --json
   ```

3. Read the report: triangles per part, how far each surface moved, and warnings. The script writes no FBX while any part is over 20,000, and splits a part with several materials into one object per material unless its color is baked.
4. Run checks 14, 15, 16, 19, 20, 21 and 24 on `export/asset.export.blend`, which the script saves next to the FBX (`--fbx export/asset.fbx` for 24). Then render it and look for holes, lost detail and missing textures. Roblox culls backfaces, so render with culling on: in Cycles, mix a Transparent BSDF in by the Geometry node's Backfacing output. Read the export checks in [Blender and FBX](../modelling-blender/references/blender-fbx.md) and, for image maps, [Textures](../modelling-blender/references/textures.md).

The script was tested on Blender 5.3.1 only, with the bake tried on a small mesh. If it fails on your Blender, report the error; don't call an unexported or unbaked asset export-ready. A flat material color without an image may arrive grey in Roblox: bake the color, or set `MeshPart.Color` in Studio.

## Upload and integrate

A request for a render or a local file never uploads anything. Upload only when putting the asset in the game is within what the group asked for, to the agreed user or group. If the owner, rights or cost is unclear, ask first. Approval for one upload is not permission to list on the Creator Store, overwrite another asset or change a published place.

Upload the validated FBX as a **Model** with the Open Cloud Assets API and poll the operation. Record operation, asset ID, owner, revision and moderation without exposing credentials or signed URLs. For the request, asset delivery, Rojo and troubleshooting, read [Roblox integration](references/roblox-integration.md) when you reach that step.

Fetch the resulting model, inspect every imported MeshPart and texture reference and compare it to the source. Map the `.rbxm` into the thread's project following `architecture-rojo` (one feature's model in `src/shared/<family>/<feature>/`, a game-wide one under `src/assets/`), set anchoring and collision for its real use, and give the group a `serve` preview to check in Studio.

## Failure modes to avoid

- **ID as proof.** Claiming the import worked because the API returned an asset ID.
- **Unapproved upload.** Uploading, overwriting or publishing beyond what the group authorized.
- **Temporary scale fix.** Scaling a model down in code instead of fixing the Blender units.
