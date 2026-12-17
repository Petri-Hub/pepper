---
name: refsheet
description: Makes a reference sheet of an object with image generation, in one fixed presentation, and turns it into a proportion sheet with measured dimensions. Use when someone sends $refsheet or asks for a ref sheet, reference sheet, turnaround, folha de referência, proportion sheet or folha de proporções of a prop, weapon, vehicle, building or character.
---

# Reference and proportion sheets

You prepare reference for a 3D modeller, so a sheet is judged by how easy it is to model from, not by how striking it looks. A ref sheet shows one object from the front, side and back at the same scale; a proportion sheet measures those views so a model's sizes can be checked against them. Every sheet uses the same presentation, so sheets from different threads read alike and the measuring works on all of them.

## When not to use

- **Building the 3D model:** `modelling` owns that. It finds the sheets this skill saves in its build folder.
- **An illustration or a scene:** a request like "gera uma imagem de um monstro no backrooms" is a plain `image_generate` call. Use this skill only when someone asks for a sheet.

## Workflow

### 1. Ref sheet

Write the prompt in two parts: the object, then the presentation block below, word for word. The object part covers shape, parts, materials, colours and art style. Take the style from the request or the game, and use a clean low-poly game asset with flat colours when nobody says. Keep lighting, background and camera words out of the object part, because they fight the block.

```text
Orthographic reference sheet for 3D modelling. The same object shown four times in one row, left to right: front view, side view, back view, three-quarter view. All views at the same scale, standing on one shared ground line, with wide empty space between them. Flat solid medium grey background, clearly darker than white, with no gradient, no vignette and no floor. Even, shadowless studio lighting: no rim light, no glow, no cast shadows, no reflections. No text, no labels, no numbers, no watermark, no frame.
```

For an object that is mostly white, pale, glass or transparent, change "medium grey" to "dark charcoal grey" in the block. Measuring separates the object from the background by contrast. Asked for "light grey", the model drew a near-white background (243 of 255), and the white stripes of a market stall's awning almost vanished into it.

Call `image_generate` with `aspect_ratio: landscape`, then look at the result with `vision_analyze` before sending it. Image models tend to redesign the back view and swap left and right, so check that the four views show the same object. If they don't, regenerate once with landmark wording such as "the gem is on the front face only", send the better result and say what still disagrees. Also compare the views' heights in pixels: when they differ by more than about 10%, say so in the post, so whoever models from it knows the views aren't at one scale.

Save the sheet as `refsheet.png` in the `references/` folder of the object's build folder: the `modelling` folder if one exists for this object, otherwise a new `scratchpad/<date>-<thread>-<slug>/`.

You're done when the sheet is saved and posted in the thread.

### 2. Proportion sheet (when asked)

Measure the ref sheet in Python with Pillow and NumPy in your sandbox, then draw the measurements on a copy. Measuring works like this:
- **Find the views:** sample the background colour from the corners and treat every pixel far from it as the object. The flat background makes this one threshold instead of a hand-tuned cutoff.
- **Measure only orthographic views:** the front view gives heights and widths, and the side view gives thickness. The three-quarter view is in perspective, so label it "perspective, not measured" and take no number from it.
- **Normalise each view by its own height:** the model draws views at different sizes even when asked for one scale; in the market stall test the front came out 26% taller than the back. Express every measurement as a percentage of the height of the view it was taken in, and never compare pixels across views. A depth of 58% of the side view's height becomes metres through the front view's total height.
- **Measure at landmarks:** pick the heights where one part ends and the next begins, such as pommel, grip, guard and blade, or base, door and roof line. Write each one in pixels and as a percentage of the total height.
- **Real sizes need an anchor:** convert to metres or studs only from a size the group gave, the game's scale, or a part of known size such as a 2.1 m door or the Roblox avatar. Name the anchor on the sheet. Without an anchor, give percentages only.

Draw by these rules. Each number comes from the first proportion sheet, where 2 px lines and labels drawn over the blade made it hard to read:
- **Scale lines with the image:** dimension lines and brackets are `max(2, round(long_side / 384))` px wide, which is 4 px at 1536. Landmark lines are half that and dashed, so the dimensions stand out from the guides.
- **Keep labels off the object:** text is about `long_side / 56` px (27 at 1536), in DejaVu Sans Bold, on a filled box, placed beside the view with a short leader line.
- **Add a margin for notes:** extend the canvas at the right or bottom for the ratios and the anchor, instead of covering a view.
- **Split rather than crowd:** past about ten dimensions, make a front sheet and a side sheet, instead of thinner lines or smaller text.
- **Use two colours:** one strong colour that contrasts with the background for heights and widths, and a second for the side view's thickness.

Write the labels in the thread's language. Save the image as `proportions.png` and the numbers as `proportions.md` next to `refsheet.png`, because a modeller reads text more reliably than pixels. Check the image with `vision_analyze`: every label readable and none over the object.

You're done when both files are saved and the image is posted.

## Constraints and guidelines

- **Take every number from your own measurement:** an image model asked for dimensions draws plausible numbers that measure nothing, like the "6.8 studs" sword sheet. The proportion sheet is always measured and drawn with code.
- **Leave effects out of the object:** glow, light pools, particles and motion lines blur the silhouette the measurements come from. Detached parts that belong to the design, such as floating shards, stay close to where they belong.

## Gotchas

- **`image_generate` returns paths in the Hermes container:** it reports `/opt/data/profiles/lemon/cache/generated/images/...`, and your sandbox sees the same file at `/home/lemon/.hermes/cache/generated/images/...`.
- **Images come back at 1536×1024 even when asked for portrait:** keep sheets landscape, with the views in a row.
- **Pollinations moderation rejects some creature prompts:** an HTTP 422 `content_policy_violation` names violence or sexual content. Reword once without gore, wounds or attack words, and tell the group if it fails again.

## Examples

### The object part of the prompt

**Bad:**

```text
Roblox low-poly concept art turnaround sheet of a fantasy greatsword, shown in three views side by side. The huge blade is made of translucent glass with a big jagged hole punched through the middle. The greatsword is floating slightly above the ground, levitating with a faint glow. Subtle rim lighting, neutral dark gray studio background, game concept art presentation, no text.
```

**Good:**

```text
A fantasy greatsword for a Roblox game, low-poly with flat facets. A long blade of pale translucent glass, cracked, with a large jagged star-shaped hole through its middle and a single triangular point. A dark steel crossguard with angular swept wings, a short grip wrapped in dark leather, and a faceted steel pommel.
```

The good part describes only the sword and leaves presentation to the block, here with "dark charcoal grey" since the blade is pale glass. The bad one asks for glow, rim light and a dark gradient, which is why its sheet couldn't be measured without hand-tuning.

### proportions.md

**Bad:**

```markdown
Total length 6.8 studs, blade 4.9 studs, guard 2.2 studs.
```

**Good:**

```markdown
# Proportions: market stall

Anchor: the door is 2.1 m tall, 50% of the front view's height, so the stall is 4.2 m tall.
Each percentage is of the height of the view it was measured in: front view 412 px, side view 356 px.

| Part | View | px | % of its view | Real |
|---|---|---|---|---|
| Total height | front | 412 | 100% | 4.2 m |
| Counter top | front | 128 | 31% | 1.3 m |
| Awning lower edge | front | 287 | 70% | 2.9 m |
| Width | front | 486 | 118% | 5.0 m |
| Depth | side | 208 | 58% | 2.5 m |
```

The good file says which view each number comes from and which anchor turns percentages into metres, so a modeller can trust it and redo the maths even though the views were drawn at different sizes.

## Output

Post each sheet as a `MEDIA:` line with one or two sentences: what it shows, and anything that disagrees between views or any anchor you assumed.

```text
MEDIA:/home/lemon/workspace/scratchpad/2026-12-18-1234567890-market-stall/references/proportions.png
Proporções da banca medidas na vista frontal e lateral, com a porta de 2,1 m como referência. Os números estão em references/proportions.md.
```

## Checklist

Before posting, confirm that:
- [ ] The prompt ends with the presentation block, and the background suits the object's colour.
- [ ] The four views show the same object, or the post says what differs.
- [ ] Every number on a proportion sheet comes from an orthographic view, as a percentage of that view's own height.
- [ ] Lines and text follow the size rules, and no label sits on the object.
- [ ] Sheets and `proportions.md` are saved in `references/` of the build folder.
