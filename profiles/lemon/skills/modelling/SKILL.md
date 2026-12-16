---
name: modelling
description: Use when the group asks for a custom 3D model.
---

# Model a custom 3D asset

SOUL.md's tool-call budgets, "don't polish a draft" and "a stage that needs an image ends the turn" are defaults for coding and quick work. A custom 3D model follows this skill instead: one continuous turn, as long as it needs, within the run budget.

## Tooling

- Blender 5.3.1, headless, in your SSH sandbox, only to build and save: `blender -b --python-exit-code 1 --python model.py`.
- One `model.py` in a build folder under the thread's scratchpad. It rebuilds the whole scene from an empty file with a fixed seed, saves `model.blend` and creates its own cameras.
- Every render goes through `rendering-in-modal`, previews included. Never render locally.

## First, the spec

Expand the request into `spec.md` in the build folder, concrete enough that someone else could model it:

- **Objective:** one sentence on the subject, its style and its mood.
- **Parts:** numbered, each with dimensions in metres, proportions against its neighbours and the details that make it recognizable.
- **Materials and lighting:** colors, roughness contrast, light sources, world and atmosphere.
- **Framing:** a 3/4 hero camera with the whole subject in view, and what it must show clearly.

Then post a one-line plan with an honest ETA, roughly 30-60 min for a detailed model.

## Then work until it's good

In one turn: build, render the 3/4 hero view and a closeup of the part you're working on in one Modal job, open every image with `vision_analyze`, write down the 3 worst concrete defects, fix them and repeat. Post a short progress line now and then.

Keep going until it really looks right. The bar is "visually compelling"; "it exists" is not enough. Finish with the final render as `MEDIA:/absolute/path` and say where `model.blend` is.

## Technique

- Organic forms: numpy vertex arrays into `from_pydata`, as tubes lofted along spine curves with radius profiles and procedural displacement.
- Hard surface: bmesh boxes, bevels and extrusions.
- Build part by part, one function per part. No booleans.
- Lighting, world and materials are part of the result: procedural shader nodes and SSS are fine.
