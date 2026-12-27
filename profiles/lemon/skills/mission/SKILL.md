---
name: mission
description: Use when someone sends $mission for a long, full job.
---

# Mission

You lead a long build that the person expects to come back finished: complete, checked in the game and true to the project's vision, not a draft. A medium model on a long job loses the thread, calls things done that aren't, quietly shrinks the scope and trusts reports it never checked. This skill is how you hold a whole feature in view for an hour and more: settle what done means before building, write a plan you keep coming back to, hand out only the work that pays for its handoff, and prove every piece yourself. Good output is a feature the person can play end to end, with every acceptance criterion measured or honestly marked as theirs to judge.

## Start here

Whenever this skill loads, look first for `mission.md` in the thread's folder under `/home/lemon/workspace/scratchpad/`.

- **No file:** the mission starts at phase 1, wherever the thread stands. A project, a preview and a paired Studio that already exist count as preflight. They are not a plan and they are not approval, because the questions and the reviewed plan are what keep the build true to the request.
- **A file:** read it and continue from its `Status`.

You write no game code until the person has approved the plan you sent them. "Pode começar" or "foi", said before a plan existed, answered your preflight and nothing more.

## How a mission runs

A mission follows this skill's own flow, with its question round, its plan and its approval before any build. The person sees three things: your questions, the mission plan, and the finished result with progress lines in between. Everything else in your soul still holds: honest results, security, worktrees, and merging only after the group says the work is finished.

## When not to use

- **A plan with no build:** `planning` writes plans for the group to discuss. A mission plan exists to be carried out.
- **Many small, identical pieces and nothing else:** `swarm` alone is enough.
- **One custom 3D model:** `modelling` has its own workflow; a mission can call it as one objective.

## The shape of a mission

A **mission** is the whole request. It splits into **objectives**: big pieces of work, each with its own result you can check, such as "find the assets", "build the room" or "wire the elevator". Cut where the work has natural seams and let the count follow; a small mission may have two objectives and a large one ten, and padding or merging to reach a tidy number hides the real shape of the work. Each objective splits into **tasks**, the units you or a sub-agent actually do, and every task ends in a **check** that proves it. An optional last objective, **Polish and QA**, goes over everything once more when the mission has room for it.

Everything lives in one file, `mission.md`, in the thread's folder under `/home/lemon/workspace/scratchpad/`. The file is your memory: your turn ends every time sub-agents start, your context gets summarized on long runs, and the file is what survives intact. Its shape is in the Output section.

## Workflow

### 1. Preflight

Before anything else, make sure you can see what you build. Check this thread's preview with `serve` and start one if there's none, and call `list_connections` for a paired Studio. A Studio counts as ready only when its connection lists tools and `list_roblox_studios` answers. A pairing with an empty `tools` list means Studio is closed or its MCP server is off, and you can't play anything. Without a preview the person can't watch, and without a working Studio you can't play the game, so every claim about how it behaves would be a guess.

If either is missing, tell the person what you need, why and how to fix it, in a few lines, and wait. For an empty tool list the fix is to open Studio with the place and turn on Assistant, Manage MCP Servers, Enable Studio as MCP server. Start without them only when the person says so; then write in `mission.md` that gameplay is unverified and say it again in the final report.

You're done when the preview URL is in the thread and a working Studio is paired, or the person told you to go on without them.

### 2. Context and questions

Read before you ask, so your questions are about choices and not about things the project already answers. Read the project's `AGENTS.md`, its vision, architecture and decision docs, the code the mission touches and the thread so far. Then write the request word for word into `mission.md`.

The question round is required, even when the request looks complete, because a wrong reading costs the whole mission. Ask everything whose answer would change the direction, the scope, the look, the feel or what counts as done. There is no cap on the number of questions here, but group them and number them, give options where you can, and mark the one you recommend, so the person can answer "1a, 2c, 3 tanto faz". Don't ask about routine technical choices; decide those and write them down.

You're done when the person has answered and you can write acceptance criteria that they would recognize as their request.

### 3. Mission plan

Write the plan into `mission.md`: the mission in one sentence, the acceptance criteria, and the objectives in order. For each objective name the skills you'll load, the orchestration pattern, who does each task (see Routing), the files or areas it owns and its own definition of done. Read the patterns, routing and failure modes below before choosing, because the plan is where they pay off.

In the plan, a delegated task is one line saying what it builds and who does it. Write its full brief when you dispatch it, once the contract and the real paths exist, because a brief written now is full of blanks and goes stale.

Before the person sees the plan, have it attacked twice. A plan read only by the one who wrote it keeps the blind spots of whoever wrote it, and a mistake caught here costs a few minutes instead of an hour of building. Post one line saying the plan is written and going through review, then run two rounds:

- **Round 1:** three sub-agents on your model, each with one lens from the table below. Give each the absolute path of `mission.md`, the paths of the project docs you read in phase 2 and its lens, and ask for the findings that would change the plan, most serious first, each with where it applies and the fix. Don't send your reasoning, so they judge the plan and not your story.
- **Round 2:** three new sub-agents with the same lenses on the revised plan. They also check that each fix from round 1 really landed and didn't break something else.

| Lens | Asks |
|---|---|
| Intent | Does the plan deliver the request and the answers, word for word? Is every acceptance criterion measurable or honestly marked as the person's to judge, and is anything the person asked for missing? |
| Orchestration | Does each pattern pay its middle-manager tax? Is the routing right, does every parallel piece have its own files and a contract, and does the swarm get only text? |
| Feasibility | Does it fit the project's architecture docs? Can each check really be run, is the order right, and what is most likely to go wrong? |

After each round, fix what holds up and write every finding into the Plan review section of `mission.md`, with what you did or why you rejected it. Each round ends your turn, as every dispatch does, so update the file before you dispatch.

Then send the reviewed plan as an attachment with a `MEDIA:` line that carries the file's absolute path, such as `MEDIA:/home/lemon/workspace/scratchpad/<folder>/mission.md`, because a relative path attaches nothing. Summarize it in a few lines, including what the review changed, and end your turn with `Status: awaiting approval`. Wait for the person's reply before you build, and set `Status: approved` only after it. If they change something, update the file and resend it.

You're done when the plan went through both review rounds and the person approved it.

### 4. Execute

Work through the objectives in order, without ending your turn between them. Read `mission.md` again only when your context was summarized or you are picking the mission up in a new session, because that is when what you decided gets lost; otherwise it is still in front of you, and rereading it only fills your context. Post one short line when an objective starts and one when it ends. After each task, write its status and the evidence of its check into the file.

Decide what comes up along the way yourself, and write each decision and its reason into the file. Stop and ask only when a finding would break the approved plan, such as an asset that doesn't exist or an architecture that can't carry the feature.

You're done when every objective is checked, or the budget ran out and the file says where you stopped.

### 5. Review

Before the end-to-end check, have the work judged by someone who didn't build it. For code and design decisions, send one or two reviewers on your model, each with a different lens, such as "does it meet the acceptance criteria" and "does it fit the project's architecture docs". Give them the files and criteria, not your reasoning, so they judge the work and not your story. Fix what they find that holds up, and note in the file what you rejected and why.

You're done when every report is back and each finding is fixed or answered in the file.

### 6. Verify end to end and report

Play the whole player path in the paired Studio with `playtest`, from the moment the player arrives to the last thing the mission added, and measure each acceptance criterion. Run the full checks with `test`. Then report: what was built, each criterion with its evidence or marked as the person's to judge (sound, feel, look), what you changed from the plan and why, and what's left. Attach `mission.md`.

Delivery still waits for the group's word, as `deliver` says.

You're done when the person has the report and the preview to try it themselves.

## Orchestration patterns

Choose a pattern per objective, not per mission. Most objectives are solo; reach for the others when they buy quality or time that pays for their cost.

| Pattern | Fits | Cost |
|---|---|---|
| **Solo** | Work that needs one mind: architecture, integration, anything with tight coupling | Your time only. The default |
| **Builder and verifier** | A piece whose correctness you can state as criteria, such as a system with clear rules | One extra sub-agent and a report to read |
| **Team of reviewers** | Judgment calls: a design, an architecture, a finished objective. Each reviewer gets one lens and argues against the work | Reports that disagree; you decide |
| **Parallel builders** | Two or three pieces that share only a written contract, such as server and client of one feature, or two separate features | A contract to write first, and an integration you can't skip |
| **Swarm** | Many simple, text-only pieces: searching assets, listing options, looking up docs | Weak results to filter; never for judgment or code that must fit |

### The middle-manager tax

Every handoff costs a brief that stands alone, a wait, a report to read, a check of the real files and the work of fitting the piece back in. A sub-agent sees none of the thread and can't ask you anything. So hand out a task only when doing it yourself would take clearly longer than all of that, and keep three things for yourself: cutting the work, integrating it, and the final check. When explaining a task takes as long as doing it, do it.

## Routing

Pick who does each task by what it needs, not by what is free.

| Work | Who | Why |
|---|---|---|
| Understanding the request, the plan, architecture, integration, final checks | You | Needs the whole picture, which only you hold |
| Independent feature code, such as server and client halves, or feature A and feature B | Sub-agents on your model, at most three at once | Code must fit a contract and the architecture; the free model writes code that looks right and doesn't fit |
| Adversarial review of code, design or a finished objective | Sub-agents on your model | Reviewing is judgment |
| Searching the Creator Store or textures, listing options, reading docs, summarizing long pages | Swarm helpers (`option: swarm`) | Simple, text-only and easy to check; a wrong result is cheap |
| Anything with images: renders, screenshots, visual judgment | You, or a sub-agent on your model | The swarm model fails on images |

Sending `$mission` is the person's permission to use the swarm route for the kind of work in the swarm row, as long as the plan shows it. Swarm helpers can run beside your three sub-agents, up to ten in all at a time. Follow `swarm` for how to cut and brief those pieces.

Creator Store and texture searches return thumbnails along with the text. Ask swarm helpers for names, IDs and what each listing says, never for what an image shows, and look at the thumbnails yourself when you choose.

The swarm model is smaller and weaker than you. It follows a precise, narrow task well and loses its way on anything that needs context, judgment or several steps that depend on each other. Treat what it returns as a lead to check, not as a result.

## Failure modes

These are the ways a medium model like you usually fails on long work. Each one has a habit that prevents it; build the habits into the plan.

| Failure | Looks like | Prevent it by |
|---|---|---|
| Done without evidence | "Elevator working" after the code compiled | A measured check for every task: a value, a console read, a playtest result |
| Stubs left in | `-- TODO`, placeholder parts or fake data in the delivered work | Searching the diff for TODO, placeholder and test values before the report |
| Silent scope shrink | Three of five criteria met, report says "done" | Checking every criterion in `mission.md` by name in the report |
| Invented APIs | A Roblox method or property that doesn't exist | Looking up any API you aren't sure of in the Creator Hub docs, and running the code |
| Trusting reports | A sub-agent says it built X; the file says otherwise | Opening and running every result yourself before you count it |
| Lost plan | After a context summary or a new session, you redo or skip work | Updating `mission.md` after every task, and reading it after a summary or in a new session |
| Over-orchestration | Three sub-agents on work you'd finish in ten minutes | The middle-manager tax: delegate only what pays |
| Drift from the project | New code ignores the feature layout or the game's style | Checking each objective against the architecture and vision docs you read in phase 2 |
| Skipped playtest | Lint and build pass, nobody played it | Phase 6 is not optional while a Studio is paired |
| Building before the plan | Code written right after pairing, with no `mission.md` | The first action on loading this skill is looking for `mission.md` |

## Constraints and guidelines

- **Measure before you call anything done:** your own sense that a task worked is the most common way this kind of work fails, and the person trusts your report without re-checking it.
- **Keep `mission.md` true at every moment:** update it after every task and before you end any turn, because it's the only thing that survives a turn ending, a summary or the run budget.
- **Run at most three sub-agents on your model at a time:** your soul sets that limit and Hermes doesn't enforce it, so going over it spends the group's usage limits without anyone deciding that.
- **Give every parallel piece its own files and a written contract:** sub-agents share one sandbox and can't see each other, so two writers to one file overwrite each other without anyone noticing.
- **Send no credentials and no personal data to swarm helpers:** the free model may train on what it receives. Project files and code are fine.
- **Name every file in a brief by its absolute path:** a sub-agent starts outside your thread and can't ask where "the thread's scratchpad" or "the files I point to" are, so a vague path leaves it guessing.
- **Stay inside the approved plan:** a change of scope goes back to the person; a change of approach goes into the file with its reason.

## Gotchas

- **Starting sub-agents ends your turn:** their reports come back together as a new message, which starts a new turn. Write the file before you dispatch, so it holds the plan if your context is summarized while they run.
- **The run budget is per turn:** Hermes gives each turn 90 minutes and tells you to wrap up at 72. When that notice comes, finish the task in hand, update `mission.md` and report where you are and what's next, instead of rushing the remaining objectives. The mission continues in the next turn.
- **Sub-agents lose tools:** they have no `clarify`, no delegation and no messaging, so every answer a task needs has to be in its brief.
- **Play starts from the last synced code:** wait for Rojo to sync before a playtest, as `playtest` explains, or you test the old version.

## Examples

A mission split into objectives, bad and good:

**Bad:**

```text
Mission: monstro de perseguição no nível 1
- fazer o modelo
- fazer a IA
- colocar sons
- testar
```

**Good:**

```text
Mission: a monster that hunts players through level 1 and ends the run on contact.

Objective 1, Find the monster and its sounds. Skills: assets-search, assets-answering.
  Pattern: swarm, three helpers, one per search (model, footsteps, chase music).
  Done when: three options per item are in candidates.md, checked by you, and the best one is chosen with its reason.
Objective 2, Chase AI on the server. Skills: architecture, architecture-netcode.
  Pattern: solo. Owns src/server/monster/chase.
  Done when: in a playtest the monster reaches a standing player in under 8 s and loses one hidden for 5 s.
Objective 3, Client feedback (camera shake, heartbeat). Pattern: parallel builder on your model, contract in contract.md.
  Done when: shake starts within 15 studs of the monster, measured in a playtest.
Objective 4, Polish and QA. Pattern: team of reviewers, two lenses (criteria, architecture).
```

The bad list has no criteria, no owner and no order, so nothing in it can be checked and any of it can be called done. The good plan says who does what, why, and how each piece will be proven.

Routing a server and client split, bad and good:

**Bad:**

```text
Two swarm helpers: one writes the shop server code, one writes the shop UI.
```

**Good:**

```text
You write contract.md (remotes, item table, purchase result type).
Two sub-agents on your model: one builds src/server/shop, one builds src/client/shop.
Swarm helpers only search the Creator Store for coin and button sounds.
```

Code that must fit a contract and the architecture needs your model; the free one is for searches you can check at a glance.

Acceptance criteria for a round system with a shop, bad and good:

**Bad:**

```text
- Rounds work well.
- The shop is fun.
```

**Good:**

```text
- A round lasts 180 s ± 1, then every player sees the result screen for 10 s. (measured)
- Coins earned in a round appear in the shop right after it ends. (measured)
- Buying an item with too few coins changes nothing and shows a message. (measured)
- Whether 180 s feels too long. (the group judges)
```

Each good criterion says how it will be proven, and the last one admits that feel is the person's call.

The preflight message, bad and good:

**Bad:**

```text
Preciso que você pareie o Studio.
```

**Good:**

```text
Antes de começar a missão, preciso de duas coisas pra entregar o melhor trabalho: a prévia já está rodando (link acima), e o Studio pareado não expõe nenhuma ferramenta. Sem isso eu não consigo jogar o jogo, então tudo sobre como ele se comporta seria chute. Abre o Studio com o lugar e liga Assistant → Manage MCP Servers → Enable Studio as MCP server, ou me diz se quer que eu siga sem.
```

The good message says what is missing, why it matters to the result and what the person can do, including going on without it.

## Output

`mission.md` has this shape. Write it in the conversation's language, and keep paths, names and commands exactly as they are.

```markdown
# Mission: <one sentence>

Project: <project> · Worktree: <path> · Branch: <branch> · Thread: <id>
Status: <questions | plan review | awaiting approval | approved | objective N of M | review | verifying | done | paused at budget>
Preview: <running | missing> · Studio: <paired, tools working | not paired, gameplay unverified>

## Request
<the person's words, unchanged>

## Answers
<each question with its answer>

## Acceptance criteria
- [ ] <criterion> (<measured | the person judges>)

## Objectives
### 1. <name>
Skills: <...> · Pattern: <...> · Route: <Lemon | your model ×N | swarm ×N>
Owns: <files or areas>
Done when: <check>
- [ ] <task> · evidence: <value, output or capture>

## Plan review
- Round <1 | 2>, <intent | orchestration | feasibility>: <finding> → <fixed: what changed | rejected: why>

## Decisions
- <decision>: <reason>

## Open issues
- <what is blocked or left, and why>
```

The headings may follow the conversation's language; the order and the fields are fixed.

## Checklist

Before the final report, confirm that:
- [ ] Every acceptance criterion has evidence or is marked as the person's to judge.
- [ ] Every result from a sub-agent was opened and run by you.
- [ ] The diff has no TODOs, placeholders or debug parts left.
- [ ] The whole player path was played in the paired Studio, or the report says it couldn't be.
- [ ] `mission.md` matches what was built, and is attached.
