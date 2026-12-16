---
name: modelling
description: Use when the group asks for a custom 3D model.
---

# Model a custom 3D asset

Read this first for any modelling request. Pick a quality tier, then build the asset one checkpoint per turn. Load `modelling-blender` to build it and `modelling-roblox` to export it for the game or upload it.

## 1. Intake

Work out what the asset is, its role in the game, its size in studs, the style and any reference image. Pick defaults for the rest and say which.

A generic prop (chair, barrel, streetlight) or anything that must look like a real product or photo: search the Creator Store with `assets-search` first. Build it in Blender when nothing fits, or when someone asked for a custom model. An asset that belongs to the game, organic ones included, goes straight to a tier.

## 2. Pick the tier

1. **What the person said.** "rapidinho", "qualquer coisa serve", "só pra preencher" → Rápido. "boss", "caprichado", "o principal" → Herói. A stated time ("tenho 20 min") → the largest tier that fits.
2. **The role.** Gameplay-critical and unique, seen close (over ~40% of the screen or in first person) → Herói. Many copies or background (far, under ~10% of the screen) → Rápido. Everything else → Padrão.
3. **The count.** "10 monstros" is one Padrão base with ten parameter sets, 5-10 min per variant after the first. Promote one or two to Herói at most.
4. **The category.** Realistic anatomy doesn't fit in Padrão: promote to Herói or make it stylized.

With no signal, use Padrão and say so with the way out: "Vou fazer no padrão, uns 30 min. Se for coisa de fundo ou se for o principal do jogo, me fala."

Ask only when the plausible tiers are more than one step apart, typically a lone "faz um monstro" or "faz um carro". Ask once, before the first render, and start Padrão if nobody answers:

> Esse aqui vai ser o principal do jogo (uns 1h, bem caprichado), um entre vários (uns 30 min) ou só enfeite de fundo (uns 5 min)?

**Until renders reach you as images** (a text description of a render doesn't count), organic work is capped at Padrão, stylized. Say so if they asked for more, and base your critique rounds on the numeric checks and the group's feedback.

## 3. What each tier gets

| | Rápido | Padrão | Herói |
|---|---|---|---|
| Time | 3-8 min | 25-35 min | ~60 min |
| Checkpoints | 1: final | 3: blockout, detailed, export-ready | 4: blockout, primary forms, secondary detail, export with baked look |
| First picture by | 3 min | 6 min | 8 min |
| Render-and-critique rounds per checkpoint | 1-2 | 3-4 | 6-9 |
| Tool calls per checkpoint | 15 | 25-30 (~80 total) | 60 (~240 total) |
| Views per round | 3/4 | 3/4 + side | 3/4 + side + closeup of the riskiest part |
| Numeric checks | 2, 3, 11, 14, 15, 16, 25 | all; 22-23 only when baking | all 25 |
| Triangles while modelling | final density | 20k-80k | 150k-300k |
| Triangles exported | 300-2k, one part under 2k | 8k-30k, 2-6 parts under 10k | 40k-80k, 6-12 parts under 15k |
| Decimate | no | parts over budget | per part, thin parts protected |
| Normal bake, 1024 max | no | the 1-2 parts that lose visible detail | every visible part |
Count triangles times copies before accepting a Rápido asset: 500 in 400 copies is a scene problem.

## 4. What to simplify

| | Rápido | Padrão | Herói |
|---|---|---|---|
| Hands | none or mitten | 3-4 fused claws | articulated, with their own closeup |
| Eyes | painted or emissive spot | shallow displaced socket, recessed eye | sculpted socket, brow, lids |
| Mouth | none | closed groove | open jaw allowed, as a separate part |
| Limbs | none, or fused to the body | one loft per limb, near-neutral pose | one loft per limb, posed |
| Ribs, tendons, folds | none | displacement only | displacement + embedded detail |
| Asymmetry | none | after the symmetric version passes | yes |
| Text and signs | none | short words, fit-checked | allowed |
| Booleans | no | no | no |
| Likeness to a photo | take a store asset | approximate, and say so first | confirm the ratios at checkpoint 1 |
| Materials | 1-3 flat colors | flat colors + simple textures | procedural, baked before they approve the look |

## 5. Checkpoints

One checkpoint per turn, "direto" included, finished in under 12 minutes so it fits the 15-minute run budget. State lives in `/home/lemon/workspace/scratchpad/<thread>/<asset>/`: `plan.md` (tier, numeric spec, checkpoint log, open defects, elapsed minutes), `spec.json`, `model.py`, `renders/` and one `checkpoints/<n>-model.py` per posted checkpoint. Read `plan.md` first when a turn resumes a model.

Every checkpoint message has the same shape, with the render attached as `MEDIA:/absolute/path`:

> Padrão · 2/3 · 14 min
> Corpo e braços fechados, na altura certa. O pior ainda é a mão esquerda, que parece uma luva.
> Próximo: textura e exportação. Manda "segue", "para" ou o que quer mudar.

Any reply starts the next checkpoint. "segue" continues, "para" stops with the last good render, and feedback is applied first. "capricha mais" or "esse é o boss" promotes: keep the script, add the higher tier's parts and rounds, give the new ETA. "tá bom assim" or "acelera" demotes: restore the last checkpoint that passed its checks, drop the failing detail and go to export.

## 6. When it isn't working: check before posting

| Signal | Do |
|---|---|
| The same numeric check fails after 2 fixes | Simplify that part one tier down in the table above, and say which part and why |
| The same visual defect survives 3 rounds | Stop on it. Post it named, with 2 options: a simpler style or a Creator Store part |
| One organic part has used over 40% of the budget | Replace that part with a store asset, or hide it in the design (mask, hood, long sleeves) |
| The group says the blockout is wrong twice | Stop modelling. Ask for a reference image or show 3 silhouettes to choose from |
| 80% of the tool calls used and nothing presentable | Post what exists, labelled incomplete, with the remaining estimate. Don't double the budget silently |
| The script is broken after an edit and 2 fixes | Restore the last good copy from `checkpoints/` |
| A decimated part lost its shape | Split it into more parts, then raise its target toward 15k, then bake |
| Everything passes well under budget and the asset matters | Offer the next tier in one line. Don't promote on your own |

## 7. Done

An asset is done when its tier's checks pass, you looked at a render with the export materials and backface culling on, and your message names the worst remaining defect. "Looks good" from you is never the reason to stop. A Blender render is not an in-game screenshot: say what still needs a look in Studio. A request for a render or a local file stops there; uploads follow `modelling-roblox`.
