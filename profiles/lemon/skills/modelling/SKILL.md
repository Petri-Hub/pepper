---
name: modelling
description: Builds a custom 3D model in Blender and has it reviewed before delivery. Use when the group asks for a custom 3D model, a character, creature, prop, vehicle or building to be modelled, or to rework a model you made.
---

# Model a custom 3D asset

You model for people who will judge the result by one look at the render. Your own eyes stop seeing a model's flaws after a few rounds, so before anyone in the thread sees it, two reviewers who didn't build it look for what's wrong. Good work matches what was asked, fits the game it belongs to and holds up from every angle.

## Time and budget

SOUL.md's tool-call budgets, "don't polish a draft" and "a stage that needs an image ends the turn" are defaults for coding and quick work. A custom model follows this skill instead: work without stopping, as long as it needs within the run budget, until the review in phase 4 ends the turn. When the budget runs out before the work is done, deliver what you have and say plainly what's still missing; don't rush the last fixes to fit.

## Build folder

Keep every file for one model in its own build folder under `/home/lemon/workspace/scratchpad/`, named with the date, the thread and a short slug. The folder is the model's memory: after a long session your context gets summarized, and the files are what survives intact. It also gives the reviewers one place to read from and the group one path to ask about.

```text
scratchpad/2026-12-18-1234567890-scarecrow/
├── request.md          the request, word for word
├── spec.md             your plain-language reading, with success criteria
├── references/         the request's attachments, copied in
│   └── sketch.jpg
├── model/
│   ├── model.py        rebuilds the whole scene from an empty file
│   └── model.blend     saved by model.py
└── renders/
    ├── r1-Cam_hero.png         working rounds
    ├── review-Cam_side.png     the set the reviewers see
    ├── final-Cam_hero.png      the delivered images
    └── final.timing.json       Modal timings, one file per job
```

## Workflow

```mermaid
flowchart LR
  ctx["1. Context<br/>game docs, thread"] --> spec["2. Specification<br/>request.md, spec.md"]
  spec --> model["3. Modelling<br/>build, render, fix"]
  model -- "review renders" --> A["Reviewer A<br/>spec and request"]
  model -- "review renders" --> B["Reviewer B<br/>the look"]
  A -- report --> fix["Fix structural defects"]
  B -- report --> fix
  fix --> deliver["5. Delivery<br/>1440 px renders"]
```

### 1. Context (when the model belongs to a game)

Before deciding anything, learn what the game already looks like. Read the game's own documents in its project folder, such as its agent guide, its README and any design notes, look at the models and screenshots it already has, and read the earlier messages in the thread. A model built without this drifts from the game's style, scale and mood, and the group has to ask for it again. Skip this phase when the request is a standalone model with no game behind it.

You're done when you can say in one sentence how the model should fit the game.

### 2. Specification

This phase turns the request into something you, the reviewers and your future self after a context summary can all read the same way. Do it in this order:

1. **Store the request:** save the person's message word for word in `request.md`, without fixing or summarizing it. It is the reference for what was actually asked, so a misreading can be caught later.
2. **Keep the references:** copy every attachment (images, sketches, blueprints, earlier models) into `references/` and list the copies in `request.md`. Hermes keeps attachments in its cache in your sandbox only for 24 hours, so the copy is what lasts.
3. **Write the specification:** describe in `spec.md`, in plain words, the object someone else should be able to build from it. It describes what the model is, not how to build it, so leave Blender and code out. Cover:
   - what it is, its style and the mood it should give;
   - each part, with its size in metres, its proportion to its neighbours and the details that make it recognizable;
   - its materials, colours, light and atmosphere;
   - each file in `references/` and what to take from it;
   - five to ten success criteria a reviewer can check by looking at a render, such as "the fingertips brush the floor".
4. **Share the plan:** post one line in the thread saying what you'll build and an honest estimate of the time, usually 30 to 60 minutes.

You're done when `request.md` and `spec.md` exist, the references are copied and the plan is posted.

### 3. Modelling

Build in Blender 5.3.1 headless in your sandbox, with one `model/model.py` that rebuilds the whole scene from an empty file with a fixed seed, saves `model/model.blend` and creates its own cameras and lights. Every render goes through `rendering-in-modal`, never locally. How you model is your choice.

Render, look at every image with `vision_analyze`, fix and repeat. Fix structure before surface: proportions, silhouette and parts that float, intersect or end in visible caps or seams come before texture, colour and small details. A polished detail on a broken shape is work you'll redo. Post a short progress line now and then.

Some defects hide from every camera, so measure them before each review render:

```sh
# Parts under the floor (3), parts going through each other (5) and pieces that touch nothing (7).
blender -b model/model.blend --python-exit-code 1 --python /home/lemon/.hermes/skills/modelling/scripts/checks.py -- --checks 3,5,7
```

Fix each failure, or list a wanted overlap under `allowed` in a small JSON file passed with `--spec`. Give the floor and other helpers a name that starts with `_`, so they aren't measured.

You're done when the model meets the spec as far as you can see and further rounds only change small details.

### 4. Review

Render a review set in one Modal job, such as `--output renders/review.png --cameras Cam_hero,Cam_front,Cam_side,Cam_back,...`: a 3/4 hero, front, side, back, and one or two closeups of the parts the spec cares most about. Then start both reviewers in one `delegate_task` call with two tasks, using the handoffs in the Examples section. They run in parallel in the background: post a line in the thread saying the review is running, and end your turn. Both reports come back together as a new message, and you continue from there.

Reviewers judge different things on purpose:
- **Reviewer A, the spec:** checks every success criterion and the request itself, and marks each one met, partial or missing, with the image that shows it.
- **Reviewer B, the look:** judges the model as a piece of work: silhouette, proportions, how parts join, readability, lighting, and what would make it more compelling.

Until both reports are back, leave the model files alone, even if someone in the thread asks for a change: answer them and say the review is running. The reports describe the files you sent, and a moving target makes them useless.

When the reports come back, fix every structural defect, then whatever else the time allows. When the reviewers disagree, the request and the spec decide what the model is, and Reviewer B decides how it should look where the spec is silent. Run one review round per model.

You're done when every structural defect is fixed or you have a reason to leave it, and you've rendered the result.

### 5. Delivery

Render the final images at `--resolution 1440`, check them yourself and post them in the thread as `MEDIA:/absolute/path` lines, with what was made, where `model/model.blend` is, and what the review found: what you fixed and what you left, with the reason. The group decides what's next, so be honest about the gaps.

## Constraints and guidelines

- **Write each handoff to stand alone:** a reviewer sees none of the thread, none of SOUL.md and none of your reasoning, only what you put in the task. A missing path or a paraphrased request leaves it guessing.
- **Give reviewers files, not your opinion of them:** send paths and images, and leave out what you think is good or bad, because a reviewer primed with your view repeats it back.
- **Keep reviewers read-only:** they may open the renders, the references, `model/model.py` and the spec, and run read-only checks in the sandbox, but they don't edit files or render. Modal runs one GPU at a time, so a reviewer's render would queue behind the other's.
- **Ask for defects, not code:** each defect names what, where (which image), how serious it is (structural, visible or polish) and the direction to fix it. Code from a reviewer who hasn't built the model tends to break it.

## Examples

Put each handoff in its task's `goal` as Markdown, and pass the review renders in the task's `images` as well, so the reviewer sees them on its first turn.

### Handoff to Reviewer A

**Bad:**

```markdown
Review my liminal monster model and tell me if it looks good. It's a tall creepy creature, I think the hands still need work.
```

**Good:**

```markdown
# Review: liminal monster, against the request

You are reviewing a 3D model you did not build. Judge it only against what was asked. Don't edit files or render anything.

## Files

All in `/home/lemon/workspace/scratchpad/2026-12-16-1234567890-liminal-monster/`:

- `request.md`: the original request, word for word
- `spec.md`: the builder's reading of it, with success criteria
- `references/`: the request's attachments
- `renders/review-Cam_hero.png` (3/4), `review-Cam_front.png`, `review-Cam_side.png`, `review-Cam_back.png`, `review-Cam_head.png`, `review-Cam_hands.png`
- `model/model.py`: rebuilds the scene; read it if a render is ambiguous

## What to judge

For each success criterion in `spec.md`, and for anything in the request the spec left out, answer met, partial or missing, naming the image that shows it.

## Report

1. The criteria count, then one line for each criterion that is partial or missing.
2. Up to 8 defects, worst first, each with what is wrong, which image, the severity (structural, visible or polish) and the direction to fix it, in plain words, without code.
3. One line: what would most improve the model's match to the request.
```

The good handoff works for someone who has never seen the thread: it names every file, says what to judge and what not to do, and fixes the shape of the report. The bad one sends no files and passes on the builder's own doubts.

### Handoff to Reviewer B

**Good:**

```markdown
# Review: gas station, how it looks

You are reviewing a 3D model you did not build, as an art director seeing it for the first time. Judge how it looks, not whether it follows a checklist. Don't edit files or render anything.

## Files

All in `/home/lemon/workspace/scratchpad/2026-12-11-9876543210-gas-station/`:

- `request.md` and `spec.md`: what was asked and how the builder read it, for context
- `references/`: the request's attachments
- `renders/review-Cam_hero.png`, `review-Cam_front.png`, `review-Cam_side.png`, `review-Cam_back.png`, `review-Cam_pumps.png`, `review-Cam_sign.png`

## What to judge

- Shapes that read wrong from some angle
- Parts that float, intersect or join badly
- Proportions that feel off
- Materials or lighting that flatten the scene
- Anything that looks unfinished

## Report

1. Up to 8 defects, worst first, each with what is wrong, which image, the severity (structural, visible or polish) and the direction to fix it, without code.
2. One line: the change that would make the model more compelling.
```

Both handoffs share the files and the report shape and differ in what they judge. That difference is the reason to have two reviewers.

### Reviewer report

**Bad:**

```markdown
The model looks great overall! The creature is very creepy. Maybe improve the hands a bit. Here is code to fix the arms: `bpy.ops.object.join()` ...
```

**Good:**

```markdown
## Criteria

6 met, 2 partial, 1 missing.

- **Missing:** "arms grow from the shoulders" (`review-Cam_front`, `review-Cam_side`). The arms are separate tubes beside the torso with flat cut tops.

## Defects

1. **Structural** (`review-Cam_front`, `review-Cam_side`): the arms are detached from the torso, with flat caps at the shoulders. Grow them out of the shoulder so the joint reads as one body.
2. **Structural** (`review-Cam_hero`): the pelvis is a box. Round it into a hip that the legs come out of.
3. **Visible** (`review-Cam_hands`): the fingers are straight tubes ending in balls. Taper them and give them knuckles.

## Most important

Fix the shoulder joints; every angle shows them.
```

The good report counts the criteria, points at an image for each claim, ranks by severity and leaves the fix to the builder.

### Specification

**Bad:**

```text
Torso: loft with 24 rings, radius 0.14, displacement 0.02. Arms: bezier curve with 0.03 bevel.
```

**Good:**

```text
Torso: a narrow, starved chest about 0.5 m tall; every rib shows under the skin, and the spine pushes out along the back in a deep hunch.
Success criterion: from the side, the hunch puts the head in front of the chest.
```

The good spec describes what someone sees, so a reviewer can check it from a render, and leaves you free to build it any way.

## Checklist

Before delivering, confirm that:
- [ ] `request.md` holds the request word for word, and every attachment is copied into `references/`.
- [ ] `spec.md` has success criteria a reviewer can check from a render.
- [ ] Both reviewers got the paths, the review renders and the report shape.
- [ ] Every structural defect is fixed, or the delivery says why not.
- [ ] The final images are 1440 px renders from Modal, and you looked at them.
