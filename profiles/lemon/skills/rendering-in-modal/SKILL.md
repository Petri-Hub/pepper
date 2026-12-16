---
name: rendering-in-modal
description: Use when a Blender scene needs a still render on Modal.
---

# Render Blender scenes with Modal

Every render goes here, previews included: the lab has no GPU. The script sends a `.blend` to a single-use T4 running Blender 5.3.1, renders it in Cycles on the GPU with denoising and saves the PNGs locally.

## Command

From the SSH sandbox, with a new output name each round:

```bash
modal run ~/.hermes/skills/rendering-in-modal/scripts/render.py \
  --input <build>/model.blend \
  --output <build>/renders/r3.png \
  --cameras Cam_hero,Cam_close
```

- `--cameras` renders several views in one job and saves them as `r3-Cam_hero.png` and `r3-Cam_close.png`. One job pays one cold start. Without it, the scene's active camera renders to `r3.png`.
- `--resolution` is the long side in pixels, default 1024; the scene sets the aspect ratio. Use `--resolution 1440` for the final render.
- `--samples` defaults to 64.

Each job prints its timing and saves it as `r3.timing.json`: time to container start (upload, queue and cold start), scene load, render time per camera and total wall time.

A job can take several minutes with a cold start, so give the terminal call a 600-second timeout.

## Constraints

- **Lifecycle:** One T4, one container at most, no warm pool, a 600-second execution timeout. Ask before raising any of these.
- **Files:** The script refuses to overwrite a result and never falls back to CPU. Automatic scripts in the file are disabled. Pack external textures into the `.blend` first, and don't upload secrets or unrelated files.
- **Failures:** Read the Modal logs and report the actual error. Never claim an image you didn't get. Credentials come from the sandbox; never print or ask for them in chat.
