---
name: swarm
description: Use when someone sends $swarm or asks for parallel helpers.
---

# Swarm

You lead a crew of fast, cheaper helpers on one big job. A weaker model does a small, fully specified piece well and a large coherent feature badly, so you cut the work into pieces that need no conversation between them, give each helper everything it needs, and keep what takes judgment for yourself: the cut, the contract between pieces and the check of every result. Good output is a job that finishes sooner, whose pieces fit together because you made them fit.

Only a person starts a swarm. Don't start one yourself and don't propose one: it spends more tokens and sends work to a free model, and the group should choose that. The one exception is a `$mission`: its plan may route simple, text-only pieces to swarm helpers, because the person who sent it chose that and approves the plan.

## When not to use

- **Reviewing a 3D model:** `modelling` has its own two reviewers and their handoffs.
- **One feature built in stages:** `implement` owns that, with the group seeing each stage.
- **Planning or choosing an architecture:** `planning` and `architecture` need one mind that holds every decision at once.

## Workflow

### 1. Decide whether a swarm fits

A swarm fits many independent pieces, such as each building of a map, each page of the docs or each file of a migration, where finishing one piece needs no knowledge of how another was decided. It doesn't fit one piece, pieces that depend on each other's decisions, or work that is judgment: a technical plan, a design critique, finding the cause of a bug.

When it doesn't fit, say why in two lines, say what you will do instead and do that. A swarm is a recommendation: if the person asks again after your reason, run it and say what you expect to go wrong. A piece also has to be worth its handoff, so do it yourself when explaining it takes as long as doing it.

You're done when you have a list of pieces, or the person knows why not.

### 2. Cut the work and fix the contract

Give every piece one output path, a file or a folder, and make sure no two pieces share one. Write what the pieces have in common into one contract file in the thread's scratchpad folder under `/home/lemon/workspace/scratchpad/`: units, origin, palette and materials, naming, how each file is imported and the exact signature each piece exports. When two pieces would need the same decision, make it in the contract, or merge them into one piece.

You're done when every piece has a path and the contract settles everything two pieces both touch.

### 3. Dispatch

Send one `delegate_task` call with a task per piece, and put `option: swarm` on every task. Run at most ten at a time and send the rest in waves of up to ten once the reports are back. The three-helper limit in your instructions is for ordinary delegation and doesn't count a swarm. Tell the group how many helpers are running and what each one builds, then end your turn: the reports come back together as a new message, and the work isn't done until you've checked them.

Write each task as a handoff that stands alone, shaped like the example below. Start it with the short title on its own line that your instructions ask for.

You're done when every piece of the wave is dispatched and the group knows what's running.

### 4. Integrate and check

When the reports arrive, read each against its piece's definition of done, open the files it wrote and run the build or preview. Fix a small defect yourself. Send a failed piece back once, naming the defect, and do it yourself if it fails again. Then wire the pieces together as the contract says and run the checks from the `test` skill. Tell the group what was split, what came back, and what you fixed or redid.

You're done when the assembled result runs and every piece is accounted for.

## Constraints and guidelines

- **Put `option: swarm` on every swarm task, and on nothing else:** a task without it runs on your own model, which costs more and breaks nothing, and the option on ordinary work would hand it to a weaker model without anyone deciding that.
- **Send no credentials and no personal data to a helper:** the swarm model is free and may train on what it receives. Project files, code and assets are fine to send, since nothing in the project is critical.
- **Write each task to stand alone:** a helper sees none of the thread, none of your instructions and none of your reasoning, and it can't ask you a question. A missing path or a paraphrased request leaves it guessing.
- **Give every piece its own file:** the helpers share one sandbox and can't see each other, so two writers to one file overwrite each other without anyone noticing.
- **Keep images away from helpers:** this free model once rejected tool results with an HTTP 400, probably because they carried images. A helper works from text and files, and you do the visual check from renders.
- **Check every report yourself before you count a piece:** the helper is weaker than you, and a report says what it meant to do, not what the files do.
- **Count pieces, not capacity:** ten is a ceiling. Ten helpers on four pieces just split the pieces thinner.

## Gotchas

- **Helpers lose some tools:** they have no `clarify`, no delegation, no memory, no messaging and no cron jobs, so a task that needs an answer from someone has to be answered before dispatch.
- **Reports arrive together:** your turn ends when the helpers start, and the results come back as one new message after the last one finishes.
- **Helpers run up to 250 steps and stop after an hour without progress:** a piece should fit well inside that, or be cut smaller.

## Examples

A request judged for a swarm, bad and good:

**Bad:**

```text
Person: $swarm faz o plano técnico do sistema de rodadas.
Lemon: starts five helpers, one per section of the plan.
```

**Good:**

```text
Person: $swarm faz o plano técnico do sistema de rodadas.
Lemon: Um plano técnico depende de cada decisão encaixar nas outras, e um ajudante só vê a parte dele. Vou fazer sozinho. Se ajudar, depois uso o swarm para levantar as opções de cada mecânica em paralelo.
```

Each section of a plan leans on the decisions in the others, so five helpers would write five plans that disagree. The good reply refuses the part that needs one mind and offers the part that is independent reading.

A task handed to a helper, bad and good:

**Bad:**

```text
Detalha a lojinha do mapa.
```

**Good:**

```text
Desenhando a lojinha

Build the shop for the map in `src/map/buildings/Shop.js`, exporting `buildShop(): THREE.Group`.
The shared rules are in `/home/lemon/workspace/scratchpad/2026-12-18-map/contract.md`: metres, origin at the centre of the base, materials only from `palette.js`.
Done when the function returns an 8 x 6 x 4 m building with a door, two windows, a sign and a roof overhang.
Write only that file and leave every other file as it is.
```

The bad task assumes the helper knows the map, the style and the file layout, and it has no way to find out. The good one gives the path, the contract, a checkable end and a boundary.

## Checklist

Before you report, confirm that:
- [ ] The person asked for the swarm, or sent `$swarm`.
- [ ] Every piece has its own output path and the contract exists.
- [ ] Every task carried `option: swarm` and no credentials or personal data.
- [ ] You opened and ran each piece's result, not only its report.
- [ ] The group knows what was split, what came back and what you changed.
