---
name: modelling-blender
description: Use when building or checking a model in Blender.
---

# Build a model in Blender

`modelling` picks the tier, the checkpoints and the budgets. This skill is what you do inside one checkpoint. Blender runs in your SSH workspace, with `bpy` available to scripts run by Blender.

## Before the first build

1. Create the build folder from `modelling` and write `plan.md`: the tier, a layout table (part, size in studs, position, what it sits on) and the proportions as numbers. Put what can be asserted in `spec.json`.
2. Read [the difficulty map](references/difficulty-map.md) rows for the parts this asset has. For anything organic, also read [procedural organic modelling](references/procedural-organic.md) before writing geometry.

## One model.py

The whole asset comes from one script that can run any number of times and give the same result:

- It starts from an empty scene, uses a fixed random seed and saves `model.blend` at the end.
- One `build_<part>()` per part. `ONLY=head` in the environment builds one part, for fast closeup rounds.
- 1 Blender unit = 1 stud. Z is up, the front faces -Y, the asset's left is +X.
- One object per part, named for the part. Anything that isn't the asset (floor, scale reference, helpers) is named `_Something`, so checks and export skip it.
- It creates one camera per view the tier renders, fitted to the asset's bounding box.
- Fix it with targeted edits. Don't rewrite a working script.

## The loop

One round is all six steps. The tier sets how many rounds a checkpoint gets.

1. **Build.** `blender -b --threads 4 --python-exit-code 1 --python model.py`
2. **Render** the tier's views in one command, as `rendering` describes. A new file name per round.
3. **Look** at every image, with `vision_analyze` when it isn't already in front of you. A render you didn't open tells you nothing.
4. **Write the critique** into `plan.md`, against the spec and before any verdict:
   1. the 3 worst defects: which part, where in the image, what is wrong
   2. for each, the function or constant in `model.py` that causes it, and the change
   3. any part cut by the frame or hidden behind another
5. **Run the tier's checks**, and read [numeric checks](references/numeric-checks.md) when one fails:

   ```sh
   blender -b model.blend --python-exit-code 1 \
     --python ~/.hermes/skills/modelling-blender/scripts/checks.py -- \
     --checks 2,3,11,14,15,16,25 --spec spec.json --image renders/r3-34.png --json
   ```

6. **Fix** the failures first, then the worst defect from the critique. Start the next round.

A part that looks finished at full-body distance often isn't: gaps of a few centimetres and a detached hand are a few pixels. Trust the checks for contact and attachment, and a closeup for shape.

## End of the checkpoint

Stop when the tier's rounds are used, or at about 10 minutes into the turn, whichever comes first. Then:

1. Copy `model.py` to `checkpoints/<n>-model.py`.
2. Update `plan.md`: what this checkpoint did, open defects, elapsed minutes.
3. Post the message from `modelling`, with the render and the worst remaining defect.

## References

| Read | When |
|---|---|
| [difficulty-map.md](references/difficulty-map.md) | Planning a part, or a part keeps coming out wrong |
| [procedural-organic.md](references/procedural-organic.md) | Creatures, plants, rocks, cloth, anything curved |
| [numeric-checks.md](references/numeric-checks.md) | Writing `spec.json`, or a check failed |
| [textures.md](references/textures.md) | Image textures and UVs |
| [blender-fbx.md](references/blender-fbx.md) | Blender command details and FBX settings |

For the export checkpoint, load `modelling-roblox`.
