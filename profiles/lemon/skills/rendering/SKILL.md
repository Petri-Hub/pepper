---
name: rendering
description: Use when a 3D asset or scene needs a preview image.
---

# Render a 3D scene

## Where to render

| Render | Where |
|---|---|
| Modelling rounds and checkpoint images | Your sandbox's Blender: Cycles on CPU, about 512 px, 8-16 samples, denoised. All views of a round in one command |
| The same, when the sandbox is too slow | One Modal job for the whole round, with `--cameras`, through `rendering-in-modal` |
| Hero shots and final images | Modal, through `rendering-in-modal` |

Time the first round on a model. If a round of views takes more than about 2 minutes locally, move that model's rounds to Modal and note it in `plan.md`. The lab has no GPU and shares its CPU, so don't raise the local resolution or samples.

## A round of previews

From the build folder, with the camera names your `model.py` created and a new round number:

```sh
blender -b model.blend --threads 4 --python-exit-code 1 --python-expr '
import bpy
scene = bpy.context.scene
scene.render.engine = "CYCLES"
scene.cycles.device = "CPU"
scene.cycles.samples = 12
scene.cycles.use_denoising = True
scene.render.resolution_x = scene.render.resolution_y = 512
scene.render.resolution_percentage = 100
for name in ["Cam_34", "Cam_side", "Cam_head"]:
    scene.camera = bpy.data.objects[name]
    scene.render.filepath = f"//renders/r3-{name}.png"
    bpy.ops.render.render(write_still=True)
'
```

If this Blender has no denoiser, set `use_denoising` to `False` and use 24 samples. When only the shape matters, `BLENDER_WORKBENCH` as the engine is faster, but it needs an OpenGL context: try it once and fall back to Cycles.

## Look at what you rendered

Open every image of a modelling round, with `vision_analyze` when it isn't already in front of you, and critique it as `modelling-blender` describes. A render outside a modelling checkpoint needs one look for framing and missing objects or textures before you share it. A technically successful render is not design approval.

## Workspace and presentation

Keep the source scene, required assets and renders in the thread's persistent scratchpad under `/home/lemon/workspace/scratchpad/`. Preserve the source file and don't overwrite a previous round. Share with `MEDIA:/absolute/path`, and say what the image shows and what still needs review.

## Constraints

- **Dependencies:** Check the active camera, lighting and material resources before rendering. For Modal, pack eligible assets into a copy of the scene and verify any that cannot be packed.
- **Cost:** Start small and raise quality only for a final image or after the group approved the look.
- **Data:** Send only files the render needs to Modal. Keep credentials and unrelated files out of the scene and output.
- **Failures:** If neither place can render the requested output, explain the limitation and choose a path with the group.

## Limitations

- **Roblox appearance:** Blender materials and lighting don't match Roblox. A render is a design preview, not evidence that an asset looks or works correctly in Studio.
- **FBX export:** A successful render says nothing about export or upload. Use `modelling-roblox`.
- **Animation:** Neither path above renders an animation.
