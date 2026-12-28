# 🍋 Lemon · Changelog

Newest first. Each entry is the ask in plain words, and what it became.

### 2026-12-28 · The voice says what the work found

> *"Once the sub-agent finishes, he should, like, instantly tell something, right?"*

In a live call, Lemon handed a question to a background run, the run finished in 12 seconds, and the voice then said it had no access to his computer. Hermes Talk hands the finished report to the voice, asks it to speak and deletes the report in one step, and OpenAI applies the delete before the voice reads it ([issue #283](https://github.com/TheSmokeDev/hermes-talk/issues/283)). Replaying that moment in text told the result in 0 of 8 tries, on the mini and on the full voice model, and in 8 of 8 once the delete waited for the reply.

The plugin is now pinned to the author's fix, commit `b490c95` from [PR #284](https://github.com/TheSmokeDev/hermes-talk/pull/284), which is one commit ahead of the version he ran and not released yet. It moves to the next release that includes the fix.

Applied to the live profile on 2026-12-28 with one restart. Going back means installing commit `6772e9b102d60059aa703ba4b25effb7f73a6ddc` again. Still to check with real use: a call where he announces a finished result by himself.

The voice operator list also has a second person now, someone who already uses Lemon in chat. That needed no restart, so the profile no longer says it does.

### 2026-12-27 · Hermes v1.1.1

> *"The plan here is to basically pivot to Hermes version 1.1, the most stable version that we have currently."*

Hermes moved from v0.23.1 to v1.1.1. The new version changes several defaults on its own, so the settings that keep today's behavior are now written down: plugins update only by hand (`plugins.auto_apply`), no unasked suggestions of scheduled jobs (`cron.proactive`), a step cap for sub-agents (`delegation.max_iterations`), and the voice without Hermes' added tone (`tts.openai.instructions`). Voice chat outside Discord stays `chained`.

The lab's patch that lets him see his own renders was rewritten for v1.1.1, and Better Chat moved to a version that works on it. The image now includes `libopus`, so live voice no longer depends on a package installed by hand.

The documents also catch up with what was already live: Better Chat replaced the two Discord patches and now folds comments, reasoning and statistics into collapsed sections, and the run budget is three hours instead of an hour and a half.

Applied to the live profile on 2026-12-27 after a full backup, with about seven minutes offline. He described a generated image correctly from the picture itself, and a `swarm` helper ran on `beam-contributor`. A long reply on Discord arrived complete, with its collapsed sections. Still to check with real use: a live voice call.

### 2026-12-27 · A new swarm model

> *"The swarm model that we're using, I think it is not on OpenCode Go anymore."*

`subq-savant-1.4-free` is no longer on OpenCode Go's model list, so the `swarm` route now runs `beam-contributor`. Of the two free models listed, it has a named maker (Reflection) and a stated 30-day retention; `iceman-contributor-free` is an undisclosed model with no stated retention. Neither takes images or has independent coding results. Both use what they receive for training, so the rule against sending credentials or personal data matters more than before.

Applied to the live profile on 2026-12-27 with no restart, after a config backup (`backups/config/config.yaml.20261227-swarm`). One test delegation with `option: swarm` ran on `beam-contributor` and returned its answer. Hermes refuses a `-contributor` model as a one-off startup override without acknowledgement; the delegation route is not affected, so no security setting was changed.

### 2026-12-27 · The rhythm change meets the newer fixes

> *"Can you apply 106, like merge it."*

The 2026-12-18 changes waited unmerged while the template and habit fixes of 2026-12-22 landed. `implement` stays deleted, so its new step, checking for a paired Studio before the first reply, moves to the Lemon Pairing section of his soul. `test` keeps `make draft` and `make finish`, worded without rounds or drafts.

Applied to the live profile on 2026-12-27 with no restart, together with the two changes of 2026-12-22 that were still waiting: the soul and the `create`, `modelling`, `playtest` and `test` skills, after a backup (`skill-backups/20261227-merge`). Old copies of `implement` and `plan` from the default profile had appeared in his folder on 2026-12-25, and both were moved into the same backup. The container has no `rsync`, so the skills were copied with `cp` instead of the sync script. All 77 repository files match by checksum.

### 2026-12-27 · No old memory in voice calls

> *"Remove the content of the two of them or delete them."*

His built-in memory has been off since 2026-11-02, but Hermes Talk still read `MEMORY.md` and `USER.md` from disk, so voice calls got notes from early November. Both files were deleted from the live profile after a private backup. The voice now starts from his soul alone.

### 2026-12-27 · Voice work runs as Lemon

> *"When he was delegating anything, like reading a single file, he was not coming back to me."*

Talk sent delegated work to the gateway's default address, so Pepper's profile did it, in a sandbox without Lemon's projects, and the call's memory review wrote to Pepper's memory. `TALK_API_SERVER_URL` now points at `/p/lemon`, with Lemon's own `API_SERVER_KEY`.

Applied live on 2026-12-27 without a restart. A voice call the same day confirmed it: the delegated job ran as Lemon and listed his projects in 8 seconds.

`libopus0` had been added to the running container by hand. It stays a runtime install, so a recreated container needs it again.

### 2026-12-22 · Four habits from his own sessions

> *"Those fixes sit in the repository, but at the same time he needs some instructions."*

A review of 22 game sessions since December 7 found four habits that cost people time. Two were already in his instructions and not followed, so they became a fixed step or a single command instead of more advice.

`implement` now checks for a paired Studio before his first reply and offers pairing in it. In 11 sessions none was connected, and one thread waited about 11 hours for the offer. `playtest` says that `Edit` doesn't exist while the game plays, which caused 136 failed calls. `test` uses `make draft` for a round and `make finish` once, after 424 runs of the checks in 22 sessions.

`modelling` measures parts under the floor, parts going through each other and loose pieces before a review render. The script is the one removed on 2026-12-16, back without the long reference files; people had been finding those defects by eye.

Not applied to the live profile yet.

### 2026-12-22 · A game template that catches made-up names

> *"There is some important knowledge you would find in Lemon's traces, and we could wire it up."*

A review of 22 game sessions found him calling Roblox members that don't exist, such as a bounding box on a mesh, in 9 of them. Twelve of those mistakes were run through luau-lsp in strict mode, and it reported all twelve. The `create` template now has that check as `make typecheck`.

It also gains two commands, because he ran every check in almost every round although the `test` skill says not to: `make draft` for each round, and `make finish` once before delivery, which includes the Open Cloud test.

The template's ground sat 10 studs higher than its project file says in a built place, since Studio drops a part's `Position` when it opens one. In a trial, a game built by his model from height 0 ended up buried. The position is now a `CFrame`.

Not applied to the live profile yet. Games he already created keep the old template.

### 2026-12-18 · Reasoning effort to max

> *"Set it to max, and apply it."*

Petri asked which effort levels Muse Ember 1.1 supports. A live probe through OpenCode Go returned 200 for `minimal`, `low`, `medium`, `high`, `xhigh` and `max`, and a 400 for `none` ("Supported values: [minimal, low, medium, high, xhigh, max]"). Hermes has no Ember-specific handling for OpenCode Go and passes the level through, so `/reasoning none` would make every call fail.

`reasoning_effort` goes from `high` to `max`, the top level. It costs more of the Go allowance and slows replies.

Applied live on 2026-12-18 by changing that one line in his `config.yaml`, after a backup (`config.yaml.bak-20261218-effort-max`), with no restart. New sessions pick it up.

### 2026-12-18 · No rhythm, no budgets, `$` anywhere

> *"In the fishing game session he ignored everything. Change the rule so that anything with a dollar sign name loads a skill with a close or identical name. And remove the direction we made years ago with Deepseek: all the budgeting, iteration and drafts. Lemon should get no instruction about how much time he takes unless it comes from a skill like mission."*

The session (the 20:50 fishing-game thread) had `$mission` on the last line of a long dictated message. His soul only loaded a skill when a message *began* with `$name`, so turn one ran the normal rhythm with no skill. He loaded `mission` three turns later, then built straight away: no `mission.md`, no question round, no plan, no review, no approval.

The soul's Working rhythm is gone, and nothing replaces it: the stages and the stops after each one, the tool-call budgets, "direto", "don't polish a draft" and the pitfalls that pushed rough versions. A model left alone already carries a job through, so a paragraph saying "nothing here caps your time" would only describe the default. What stays is what Hermes makes true: text beside a tool call reaches Discord as its own message, the three sub-agent limit, incoming messages mid-turn, and Honest results. A `$name` now counts anywhere in a message, and Lemon loads it before anything else.

His References gain Studio MCP, Open Cloud and Wally, the three links behind his paired Studio, his tests and his packages. All three return 200.

The `lab` entry now says what it is: a single laptop running Ubuntu with every service in Docker, and his sandbox is a Debian container on it with no GPU and no Studio.

`mission` gets the two fixes from that session. A "Start here" section makes the first action on loading it a look for `mission.md`: without the file the mission starts at phase 1 even when the project, preview and pairing already exist, and no code gets written until the person approved the plan, since "pode começar" before a plan existed only answered the preflight. And the preflight counts a Studio as ready only when its connection lists tools: the fishing session had a pairing with `tools: []`, which he found out about after eight minutes of building. He also no longer ends his turn between objectives.

His Related Projects list gains `rojo-share`, `lemon-pairing` and `hermes-better-chat`, the three projects his own work runs on besides `roblox-assets-mcp`.

The `implement` skill is deleted: Petri wants no implementation workflow for him, and the soul's Coding section, `architecture`, `test` and `deliver` already cover worktrees, structure, checks and shipping. The other skills lost the same language, reworded in their own style: `test` matches checks to the change instead of to a draft or a finish, `controls` drops the drafts and "direto" section, and `modelling`, `playtest`, `swarm` and `mission` lose their references to the old rhythm.

Applied to the live profile on 2026-12-18 by copying the new `SOUL.md` and the changed skills into his profile, after a backup of the live soul (`SOUL.md.bak-20261218-no-rhythm`) and of every skill it replaced (`skill-backups/20261218-no-rhythm`), and removing the live `implement` folder by hand, because the sync script never deletes a skill that exists only in the destination. No restart. Every live file matches the repository by checksum and Hermes no longer lists `implement`. A session that was already open keeps the old soul until it starts fresh with `/new`.

The `mission` gate and preflight fix were copied in afterwards the same way, with the previous live `mission` saved in `skill-backups/20261218-no-rhythm-gate`.

### 2026-12-18 · A reviewed mission plan

> *"Make a two-round review with three sub-agents, three adversarial reviews over the mission file he produced; make the agents judge the mission. He performs the adversarial review before delivering the file to the user."*

`mission` changes in phase 3: before the person sees the plan, three sub-agents on his model attack it, one lens each (intent and acceptance criteria, orchestration and routing, feasibility and verification), and three new ones review the revised plan and check that the round-1 fixes landed. Every finding goes into a Plan review section of `mission.md` with what he did about it, and the status line gains a `plan review` stage. Only then does he attach `mission.md` and ask for the OK, with a summary that says what the review changed.

A `report` skill that turned plans and deliveries into PNG slides was built and tested alongside this, and dropped: the slides didn't reach the quality Petri wanted.

Applied to the live profile on 2026-12-18 by copying the updated `mission` skill into his skills, after a backup of the live copy, with no restart. Hermes lists it as enabled, and the live file matches the repository.

### 2026-12-18 · Rojo 7.8.0 for every game

> *"The preview was crashing every single time. It looks like a Rojo bug, and 7.8 fixed it. Make sure every new project and the current ones don't have this issue."*

His previews died with `called Result::unwrap() on an Err value: NotFound … src/change_processor.rs line 179`, which Rojo 7.7.1 hits when a folder is deleted together with its contents. Rojo 7.8.0 rewrote that code (rojo-rbx/rojo#1381). In a clean Debian container, 7.7.1 crashed on the first nested-folder deletion with the same error, and 7.8.0 stayed up through 40 deletions in each of three runs. Rojo Share still works with it, since 7.8.0 keeps the `--address`, `--port` and `--allowed-hosts` flags it passes.

The `create` template now pins `rojo-rbx/rojo@7.8.0`, so new games start on it. The Studio plugin doesn't need to change for the fix: both versions speak protocol 5, so a 7.7 plugin connects to a 7.8 server. The 7.8 plugin adds a sound preload fix and a newer property database.

Applied to the live profile on 2026-12-18 by copying the template's `rokit.toml` into his `create` skill, with no restart. His existing games moved to 7.8.0 in the sandbox the same day, outside this repository. Each local game got a `chore(deps): bump Rojo to 7.8.0` commit on `main`, and so did the 12 worktrees with work from the last two days. `rokit install` added 7.8.0 to his tool store. Five older worktrees stay on 7.7.1 until their branch takes `main`. The retired roblox-with-swe also stays on 7.7.1, and so does the backrooms lobby thread, which Petri deleted. A preview that was already running keeps 7.7.1 until it restarts.

### 2026-12-18 · One preview link per thread

> *"A session where I wasn't even coding: Lemon keeps sending a new preview link and it's driving me nuts. He should never do this. The only causes are a branch or worktree change that makes Rojo fall. He doesn't need to restart it and he shouldn't. A tunnel he deletes or stops is a disconnection and more manual work for the user."*

Issue #100 came from a Discord thread where the collaborator reconnected the Rojo plugin five times in one afternoon. The session log shows three of the five new addresses came from Lemon stopping a healthy preview before ordinary edits, because `serve` told him to stop it before commands that create or remove many files and he applied that to every edit. The other two came from one failed `curl` read as a dead preview, then a relaunch on the busy default port that printed a tunnel address that never worked. It was not rate limiting, and Rojo Share behaved as designed.

`serve` now makes one address the rule for the whole thread. Edits, deletes and new features happen with the preview running, because stopping first turns a possible watcher crash into a certain new address. The served worktree stays on its branch, packages install before the preview starts, and a bulk change is followed by a check of `/api/rojo` instead of a restart. A preview counts as down only when no `rojo-share` process belongs to the worktree and three probes over about 30 seconds fail; a live process means a live preview, and a failed launch never justifies stopping the one that works. The preview starts with `--duration 4h` on a free port, and its address, port, worktree and expiry go in a `preview.md` in the thread's scratchpad so a summarized context does not start a second one. A real restart is announced at once with the cause. `architecture-rojo` no longer tells Lemon to restart a live preview.

The description of `serve` also covers touching a running preview, so he loads it before he acts. SOUL already said to keep the preview running between replies and is unchanged. The cause that remains is Rojo's watcher crashing and taking the tunnel with it; fixing that needs Rojo Share to restart Rojo behind the same tunnel, which belongs in its own repository. Applied to the live profile on the same day, with the earlier files kept in `backups/skills-20261218` there.
### 2026-12-18 · Missions for long jobs

> *"The only thing he's lacking is performance on long-horizon tasks. A skill called mission: he understands this is a long task and the user expects a lot of effort, no half-baked results. He creates a tunnel and makes sure Lemon Pairing is connected first, has a required round of questions, plans the work into big sub-steps, combines his skills with orchestration patterns, knows the middle-manager tax, routes simple work to the weaker swarm model and real code to his own, uses adversarial review for judgment, and plays the game end to end. One file, so I can read it."*

`mission` is a new skill for `$mission`. Lemon checks the preview and a paired Studio first and waits for them, or for the person to say go without them. He reads the project's docs, then asks a required round of questions with no cap, grouped and numbered with a recommended option each. He writes a mission plan in `mission.md` in the thread's scratchpad: the request word for word, acceptance criteria marked as measured or for the group to judge, and objectives cut where the work has natural seams, as many as it needs, each with its skills, orchestration pattern, model route, owned files and definition of done. An optional Polish and QA objective closes it. He attaches the plan and waits for an OK, then works objective by objective, keeping the file current and rereading it only after a context summary or in a new session, has the work reviewed by sub-agents on his model with separate lenses, plays the whole player path in Studio and reports each criterion with its evidence.

The skill carries the orchestration patterns (solo, builder and verifier, team of reviewers, parallel builders, swarm) with the cost of each handoff, a routing table, and the ways a medium model fails on long work, each with the habit that prevents it. It overrides the stage stops, the three-question cap and the tool-call budgets in his soul, as `modelling` does. Sending `$mission` counts as permission to send simple, text-only pieces to the free swarm route, beside the usual three sub-agents on his model, so `swarm` gains a one-line exception to "only a person starts it".

Applied to the live profile on 2026-12-18 by copying the `mission` folder and the updated `swarm` skill into his skills, after a backup of the live `swarm`, with no restart. Hermes lists both as enabled, and the live files match the repository. Before that, the skill was tested on Muse Ember 1.1 outside his profile, up to the approved plan, on three missions and one baseline without it. Execution, review and the playtest have not run yet.

### 2026-12-18 · Talking in the voice channel

> *"Better voice conversation for Lemon in Discord, with OpenAI Realtime. The voice channel is used by the group, so we need the operator rule. Does it tell voices apart in a group? Use the same key he already has, and pick a voice that exists in both Realtime and TTS."*

Lemon gets the Hermes Talk plugin, pinned to one commit. In a Discord voice channel, `/talk join` starts a live call where OpenAI Realtime listens and answers as speech, and `/talk leave` ends it. His voice messages and spoken replies in text chats keep using Whisper and OpenAI TTS.

The plugin does tell speakers apart: it follows each person's audio stream, so the operator list works per speaker. Only Petri is on it, through `TALK_DISCORD_OPERATOR_USER_IDS`, so everyone in the channel can talk to Lemon and ask for answers, while tools that change something run only for Petri's voice. The real ID lives only in the live profile. The model is `gpt-realtime-2.1-mini`, asked for as the cheap option, at about a third of the full model's audio price. The voice is `ballad`, the same as his TTS voice; all ten Realtime voices also exist in OpenAI TTS, so the choice was about sound and not about availability. The language is Portuguese.

Talk reads its own `TALK_OPENAI_API_KEY`, which carries the same OpenAI key as his voice messages, so the cost shows up on the same OpenAI project, billed by audio tokens. The microphone is open with no wake word. Known limit from the plugin: if the bot leaves and rejoins the channel, the call goes silent until `/talk join` runs again.

Applied live on 2026-12-18 at the commit pinned in the install: plugin enabled, variables added after a backup of his `.env` and config, and a container restart, which cut short the turn he was running. The first call dropped after seven seconds: the gateway's API server answered 401 because his profile could not see the gateway key, and the image has no `libopus`. Fixed by copying the key into his `.env` as `TALK_API_SERVER_KEY`, installing `libopus0` in the container and restarting once more with no agent running. Petri also asked for one command instead of two, so `discord_auto_join` is on and `/talk join` is enough. `hermes talk doctor` passes with 8 checks, 0 failures and 3 warnings: the terminal-audio extra and a Hermes realtime-provider hook that Discord calls do not use. A real call then ran for over a minute: `/talk join` connected, the bot received 463 voice frames with none failing to decrypt, and the call's transcript was handed to memory. Still unchecked: whether the model is told who is speaking, and a call with someone other than Petri, to see a tool refused. The `libopus` install is not part of the image, so a recreated container loses it until the lab repository carries it.

### 2026-12-18 · A swarm of helpers

> *"Weaker models aren't good at huge features. The swarm idea is to give many of them a smaller piece each at the same time, instead of one bigger model doing it all. For the map, each shop is a container and one agent works on each. It can be refused: a technical plan shouldn't be split, because each helper only has a piece of the context. And only the user uses it, not him."*

`swarm` is a new skill for `$swarm`. Lemon decides whether the job is many independent pieces, and says why not when it is one piece, depends on shared decisions or needs judgment, such as a technical plan. When it fits, he writes a contract for what the pieces share, gives each piece its own file, and sends one task per piece with `option: swarm`, up to ten at a time and more in waves. Each task stands alone, because a helper sees none of the thread. When the reports return he opens and runs each piece, fixes small defects, sends a failed piece back once and assembles the result himself. A person has to start it: he neither starts a swarm nor proposes one. No credentials and no personal data go to the free model; project content is fine to send.

If the group asks for a swarm that doesn't fit and repeats the request after his reason, he runs it and says what he expects to go wrong. That choice was not settled with Petri and is the skill's default.

Applied to the live profile on 2026-12-18 by copying the new `swarm` folder into his skills, with no restart and nothing replaced. Petri tried it on a real job and found it good enough to keep; it will be improved with use.


### 2026-12-18 · A free model for swarms

> *"I want to test a swarm skill on him. By default his sub-agents should use the same model he uses, but when I use the swarm skill I'll instruct him to call only one specific model."*

Lemon gets the official Advanced Delegation plugin and one named route, `swarm`, that runs `subq-savant-1.4-free` on OpenCode Go. Delegation stays as it was: a task without the new `option` field inherits his model, because no `default` route is set. The swarm skill, still to be written, will tell him to pass `option: swarm`, and the list holds only that name. The plugin's own `model-routing` skill is disabled, since it would have him send ordinary tasks to the cheapest route.

Checked before applying: the plugin's code, which makes no network calls and writes no files; and, on the live config, Hermes' own route resolver. A task with no option keeps his model, `option: swarm` resolves to `subq-savant-1.4-free` on `opencode-go` with its key found, and an invented name is refused. `option` is not required in the tool schema. No sub-agent was run on the free model yet.

Ten at once for swarms, three for the rest: `delegation.max_concurrent_children` goes from 3 to 10, and his SOUL says to hand out at most three sub-agents at a time unless a skill, such as the swarm one, says to run more, up to ten. Hermes has one cap for every delegation, so the three is a rule he follows and not one it enforces. He also declines, politely, a request for more than three standard sub-agents.

Applied to the live profile on 2026-12-18 with no restart and no active agents, after a backup of the config and SOUL. Chats already open keep the old delegation mode until `/new`. The free model has failed before on tool results that carry images, and a free model may train on its input, so the first swarm run needs watching.

### 2026-12-17 · An hour and a half per run

> *"Can you open a PR to raise the budget to two hours?"* Then, after the trade-offs: *"Let's go with 1:30."*

`agent.run_budget_seconds` goes from 3600 to 5400. The wrap-up notice that asks him to deliver what he has moves from 48 to 72 minutes, and the turn is still not cut off. Two hours was the first idea; 90 minutes gives the same relief from slow renders with less exposure when a run gets stuck. The 500-step cap stays as the safety limit, and sub-agents are unchanged: 250 steps each and a stop after an hour without progress. The trade-off is that a stuck run can now use up to 90 minutes of the OpenCode Go usage limits before the notice arrives, and Petri can still stop it with `/stop`.

Applied to the live profile on 2026-12-17 with `hermes -p lemon config set agent.run_budget_seconds 5400`, after a config backup and with no restart. Hermes reads the value when it creates the agent for a turn, so a thread already mid-turn keeps the old hour until its next turn; the first run longer than an hour is the real check.

### 2026-12-17 · Seeing what he is doing

> *"We need to create a plugin of our own: a tracker with a better sub-agent display and thread tracking with emojis."*

Lemon gets the [Better Chat](https://github.com/Petri-Hub/hermes-better-chat) plugin. It reacts on the first message of each thread, so the channel shows every thread's state (⏳ working, ✅ done, ❌ failed, ❓ waiting for an answer, including when he ends a reply with a question) and posts a list of his sub-agents under his reply that updates as they finish. Hermes' own Discord reactions are off (`discord.reactions: false`), because they marked a message ✅ as soon as he handed work to sub-agents. His SOUL now tells him to start each sub-agent task with a short title, which is what the list shows. The list is in Portuguese. His tool-progress lines now show as a block quote while he works, through a second lab patch (Petri-Hub/lab#75).

Applied to the live profile on 2026-12-17 after a config and SOUL backup, with a gateway restart. A first test showed the reaction jumping to the latest message in the thread, so it was changed to stay on the first message, and the plugin was updated in place without a restart. The quote patch needed a gateway restart, done with no active agents; Petri saw the quoted lines in a live thread.

### 2026-12-17 · Tools he kept looking for

> *"Can you check if he is not trying to use or relying on other things that we should add, because then we do it in one pass."*

A scan of his tool calls since the move to OpenCode Go found programs he reached for that the sandbox didn't have. The image gains Lune 0.11.2, which runs Luau and reads `.rbxm` and `.rbxl` files without Studio, plus `file`, `xxd`, SciPy and `ss` from Debian. `sox`, `node` and `pip` were left out: ffmpeg covers audio, `node` came up once and he has venv.

The live sandbox gets them once the image is published and his container is recreated.

### 2026-12-17 · Three sub-agents, an hour each

> *"Put the limit back to one hour for each subagent, and he can have at most three at the same time."*

`delegation.max_concurrent_children` goes from 2 to 3, and `delegation.child_timeout_seconds` from 600 to 3600. The timeout counts time without progress, so it is how long a stuck child can sit before it is stopped.

Applied to the live profile on 2026-12-17 without a restart, after a config backup.

### 2026-12-17 · Muse Ember 1.1 as his model

> *"Help me change his model to Muse Ember 1.1 by default."*

Lemon's default model on OpenCode Go goes from `deepseek-v4.1-flash` to `muse-ember-1.1`. `model.supports_vision` is on, because the model was released after his Hermes version and Hermes would otherwise send his images to another model to be described.

Applied to the live profile on 2026-12-17 without a restart, after a config backup. Tested through his profile with an attached image, an image opened with `vision_analyze` and a run on the default model.

### 2026-12-17 · Stopping only his own preview

> *"Let's update the skill, and add some text to inform that this happens, like a gotchas section."* (#85)

Every game's preview starts with the same command, so when one thread cleaned up with `pkill -f 'rojo-share serve'` it took down the previews of the other threads. `serve` told him to kill any process that matched `rojo-share`, `rojo serve`, `cloudflared` or `zrok`.

It now stops a preview by the folder it was started from, which is the thread's worktree, and has a Gotchas section with what happened and how it looks from the other side.

Applied to the live profile on 2026-12-17 without a restart, after a backup.

### 2026-12-17 · Tool messages cleaned up on Discord

> *"It would be interesting to have a way to clean up the chat messages that are tool execution, and keep more of your messages and the user's."* (#81)

`display.platforms.discord.cleanup_progress` is on, so Hermes deletes his tool-progress and "working" messages after a successful reply. His narration and replies stay, and a failed run keeps everything. It happens on its own, so there is no `$purge` command.

Hermes v0.23.1 can't delete messages on Discord, so the lab carries the function v0.23.2 added as a patch (Petri-Hub/lab#74).

Applied to the live profile on 2026-12-17, with a Hermes restart while he was idle.

### 2026-12-17 · Reading dictated messages

> *Fix #83: a lot of messages are dictated and come out wrong. If it's understandable, go ahead; if not, look it up or clear the doubt with the person.*

The dictation paragraph in his soul only applied to words that affected something he was building. It now covers any message, including ones where the person corrects themselves halfway through, and has him check the thread, the project or search before asking one short question. It stays in the soul instead of becoming a skill, so it doesn't depend on him deciding to load it.

Applied to the live profile on 2026-12-17 without a restart, after a backup.

### 2026-12-17 · Installing a project's tools without a trust prompt

> *Fix #82: the Wally packages can't be installed, and it happened in other sessions too.*

`install` ran `rokit install`, which asks for approval of each untrusted tool and fails in a shell with nobody to answer. The skill only runs `wally install` after that succeeds, so packages were left uninstalled. It now runs `rokit install --no-trust-check`, as `create` already does, which means he installs whatever tools a project's `rokit.toml` pins.

Applied to the live profile on 2026-12-17 without a restart, after a backup.

### 2026-12-16 · Dev controls for testing games

> *"A skill called DevEx, to reflect, audit and improve the development experience of the project, and above all make it easier for the agent to test the game: a spawn control, a high-level API to spawn a monster, checking the lighting. The lighting module should own the lights-off button, not DevEx, or we get spaghetti code. With context, the agent tackles it; without context, it looks at the game's routine and checks what can be done."*

- `devex` gives each game a `dev/devex` feature that holds only a list of controls, a plain panel opened by an `InputAction`, and the entry point `ServerStorage.DevEx.Run`, which Lemon calls with `execute_luau` during a playtest.
- The feature that owns the state implements and registers each control, such as `world/lighting.off`. The control goes through the game's own functions and returns what it did.
- Controls exist only in Studio, checked on the server, and never touch data stores.
- Asked for a specific control, he builds it and proves it in a playtest. Asked for nothing in particular, he learns the game's routine from its docs and code, checks the existing controls, and reports the missing ones ranked by setup time saved. He builds only what the group picks.

Applied to the live profile on 2026-12-16 without a restart.

### 2026-12-16 · Reference and proportion sheets

> *"With image generation he can produce reference sheets and turnarounds of objects. Give him a predefined style so the sheets come out alike, and help him build the proportion sheet so the 3D model's sizes can be corrected."*

The sword's sheet came out dark, with gradients and rim light. Its first proportion sheet was measured in pixels, which worked, but had 2 px lines and labels on top of the blade.

- `refsheet` adds a fixed presentation block to every prompt: four orthographic views on one ground line, a flat medium grey background, shadowless light and no text. Pale or glass objects get dark charcoal grey instead.
- The proportion sheet is measured by Lemon in code, never drawn by the image model. Each view is normalised by its own height, because the model draws views at different sizes. Real sizes come only from a named anchor.
- Line and label sizes scale with the image, notes go in a margin, and the numbers are also saved in `proportions.md`.

Applied to the live profile on 2026-12-16 without a restart. Tested with a market stall: the first sheet came out near-white with the views up to 26% apart in size, which led to the medium grey background and the per-view measurement.

### 2026-12-16 · First-time tip only once

> *"This first time tip appears EVERY TIME, no matter how much time passed."*

- Hermes marks the busy-message tip as seen in the default profile's config but checks Lemon's, so the "First-time tip" came back on every message sent while he was working. Both first-time tips are now marked as seen in his own config.

### 2026-12-16 · No fallback model

> *"Deactivate the fallback model."*

- Lemon no longer falls back to DeepSeek's per-token API when OpenCode Go hits a usage limit or is unavailable; he answers only on Go, and stops answering until Go is back.
- `DEEPSEEK_API_KEY` is no longer used.

### 2026-12-16 · Image generation through Pollinations

> *"Configure image generation for Lemon, the Pollinations provider; for the model, use only microsoft/mai-image-2.7-flash."*

- Lemon gets the `image_gen` toolset. Hermes' OpenAI image plugin points at Pollinations' OpenAI-compatible endpoint with `microsoft/mai-image-2.7-flash`, the only model he can use.
- The key is `POLLINATIONS_API_KEY` in his environment.

### 2026-12-16 · Adversarial review for modelling

> *"Check if playing adversary review will improve the model quality. Give Lemon the ability to use sub-agents. Contextualization, specification, modelling, a review with two separate agents, then delivery. Every step needs an explanation of why it needs to be done. Keep it high level, with a lot of examples, especially on the review handoffs, and almost no Blender content, to keep DeepSeek with freedom."*

In the first run of the minimal skill, the monster's arms stayed detached from its torso for nine render rounds while his own reviews fixed the tongue and the fingertips.

- `modelling` has five phases, each with its reason: context from the game's docs when the model belongs to one, a word-for-word `request.md` and a plain-language `spec.md` with success criteria, modelling, one review round, and delivery.
- The review sends a set of renders to two sub-agents in the background. Reviewer A checks the success criteria and the request; Reviewer B judges the look. Both return ranked defects without code, and he leaves the model alone until both reports are back.
- The skill shows full handoffs for both reviewers and a good and a bad report, and drops the Blender technique notes.
- He gets the `delegation` toolset, capped at two children at a time and 10 minutes without progress.

### 2026-12-16 · Modelling as close to the arena as possible

> *"Make him as close to the arena as possible. Remove the skills, make one with as little text as possible that just states his tooling and how he should do it. Upgrade the Blender in his sandbox, larger and better previews, a one-hour run budget. Remove everything that is Roblox and focus on generic modelling."*

The tier and checkpoint design from earlier the same day cut his turns at 12 to 15 minutes and capped previews at 512 px on CPU. The same model did its best work in the arena with a short brief, Blender 5.3.1 and a long uninterrupted run.

- `modelling` is one short skill: write a spec, then build, render, look and fix in one turn until it looks right. It overrides the draft budgets in his soul, which now points to it.
- `modelling-blender` and `rendering` are deleted. `modelling-roblox` is removed for now, so he has no export or upload workflow for models; Git history keeps it for when that comes back.
- His sandbox and the Modal render image both move to Blender 5.3.1, the arena's version.
- Every render goes to Modal again, previews included: 1024 px on the long side, 64 samples, Cycles on the GPU with denoising, and 1440 px for the final. Each job saves its cold start, scene load and render times in a JSON file.
- The run budget goes from 15 minutes to one hour, so Hermes' wrap-up notice arrives at 48 minutes.
- Two lessons that existed only in his live `architecture-rojo` and `serve` skills are now in the repository copies, so a sync doesn't erase them.

Applied live the same day: both images published, the skills and soul copied over, the run budget set, and the deleted skills removed from his profile by hand, since `sync-skills.sh` doesn't delete skills. `procedural-organic-mesh`, which he wrote himself and which existed only live, was deleted in the same step. Test renders on the T4 used OptiX; the GPU wait varied from 6 seconds to 4 minutes.

### 2026-12-16 · Quality tiers for custom modelling

> *"This workflow needs to be adaptable. Lemon asks the user which level they want, or understands it from the complexity of the problem. In not every scenario will the model be able to judge, and we can give him some tips. Sometimes we're going to need a one-hour model because it's going to be the single monster on our game, but sometimes it's one monster from ten. Maybe the gas station is more about decoration, so instead of one hour we could go with 30 minutes."*

The same DeepSeek model built good assets in a local benchmark and poor ones as Lemon, where it had a 15-call draft budget, one look per render, a no-polish rule and a warning that curved meshes are unreliable.

- `modelling` picks one of three tiers from what the group says and the asset's role: Rápido (about 5 minutes), Padrão (about 30) or Herói (about an hour). It asks one question only when the role is unclear. Each tier has its checkpoints, render rounds, triangle targets and what to simplify.
- A model is built one checkpoint per turn, inside the existing 15-minute run budget, with its state in a `plan.md` so the next reply picks it up, promotes it or demotes it.
- `modelling-blender` is a loop of build, render, look, critique, check and fix, with references for what is hard, procedural organic shapes and the numeric checks. `checks.py` runs the 25 checks, such as floating parts, overlaps and triangle counts.
- `modelling-roblox` exports with `export_parts.py`, which splits by part, decimates under Roblox's 20,000-triangle limit and can bake normal and color maps.
- Preview rounds render in his sandbox's Blender. Modal keeps hero and final renders, and `render.py` takes `--cameras` to render a round's views in one job.
- In his soul, the draft budget and the no-polish rule now apply to quick drafts only, and Creator Store first applies to generic props and real-product likeness.
- Until renders reach him as images, organic models are capped at Padrão. The Hermes patch for that is separate.
- The time and round numbers come from single benchmark runs or are estimates. No benchmark was run on this version.

Not yet applied to the live profile. It needs `sync-skills.sh` and the new soul copied over. Both scripts were tested on Blender 5.3.1 only and need one run on the sandbox's Blender, `--cameras` has not run on Modal, and local preview times have not been measured in the sandbox.

### 2026-12-15 · Model name in the footer

> *"Any way we can add the model name before the time and context usage?"*

The footer on Lemon's final replies now starts with the model, for example `deepseek-v4.1-flash · 8% · 2s`.

Applied to the live profile on 2026-12-15 without a restart, after a config backup. The footer renderer was checked with the new fields.

### 2026-12-15 · Natural wording in the usage report, closed issues in the feedback summary

> *"Keep the squares, in more natural language: 5 hours, 0% used, resets tomorrow. And in the feedback issues cron job, add the issues closed in the last two days."*

- Each line of the OpenCode Go usage report now reads like `5 horas, 0% utilizado · reseta amanhã às 01:38`. The first square stays colored at 0%, since a row of only empty squares looked broken in Discord.
- The 05:00 feedback summary lists the issues closed in the last two days, in the same format as the open ones and as many as fit under Discord's 2,000-character limit. The script lives in his workspace, so that change has no file in this repository.

Applied to the live profile and sandbox on 2026-12-15. The usage report was posted to the channel; the feedback summary was verified with one run triggered by hand.

### 2026-12-15 · Color the OpenCode Go usage report

> *"Any suggestion to make it more colorful? And possibly drop the snippet?"*

The usage report no longer uses a code block. Each limit is one line with a bar of emoji squares, green below 50%, yellow from 50% and red from 80%.

Applied to the live profile on 2026-12-15 and verified with one run triggered by hand.

### 2026-12-15 · Post the OpenCode Go usage twice a day

> *"I want a cron job that continuously tells how much usage we have. Same place as the feedback one, only OpenCode, at 5am and 18h, with the hour big: # [🍋] Uso do OpenCode Go (18:00)."*

- Added `scripts/go-usage.py`, which reads Go's usage endpoint with the key from his profile `.env` and prints the three limits with their reset times in São Paulo time.
- Scheduled it at 05:00 and 18:00 as a no-agent cron job, delivered to `#lemon-routines`.
- Left out on purpose: the DeepSeek balance, and a tool for Lemon to check usage himself. `/usage` covers checking during the day.

Applied to the live profile on 2026-12-15 without a restart. One run was triggered by hand and delivered to the channel.

### 2026-12-15 · Let Lemon edit his projects' AGENTS.md without an approval

> *"He needs to be able to edit the AGENTS.md file. How can we deactivate this protection?"*

Hermes asks a person to approve every write to an agent-instruction file, even with auto-approve on. While Lemon was updating a game's feature table, the prompt went unanswered for five minutes and the edit was blocked (issue 68).

- Set `security.protected_instruction_files` to `false`. There is no per-file option, so it also covers `CLAUDE.md`, `.cursorrules`, project `.hermes/` files and project files named `SOUL.md`. His own soul is outside his sandbox and unaffected.

Applied to the live profile on 2026-12-15 without a restart, after backing up `config.yaml` to `backups/20261215-instruction-files/` in his profile. Through the running gateway he created an `AGENTS.md` with `write_file` and changed it with `patch`, with no approval prompt.

### 2026-12-15 · Move DeepSeek to OpenCode Go, with 200k context and high reasoning

> *"I've just bought OpenCode Go, wire it only for Lemon. The model remains the same, DeepSeek, but context goes up to 200k, and reasoning at high as default. Add a fallback to DeepSeek API tokens."*

- Changed `model.provider` from `deepseek` to `opencode-go` and `model.default` from `deepseek-flash` to `deepseek-v4.1-flash`, Go's ID for the same Flash model. Side tasks on `auto` follow the main model.
- Raised `model.context_length` from 150,000 to 200,000. Compression stays at 85%.
- Raised `agent.reasoning_effort` from `low` to `high`.
- Added `fallback_providers` with `deepseek-flash` on DeepSeek's API, so Go's 5-hour, weekly and monthly limits move him to per-token billing instead of stopping his replies.
- Added `OPENCODE_GO_API_KEY` to `.env.example`. `DEEPSEEK_API_KEY` stays, now for the fallback.
- Hermes disables images in tool results on Go, so `vision_analyze` and Studio captures go through a text description from the same model instead of reaching him natively.

No lab change is needed: the provider is built into Hermes and the key lives in his profile `.env`.

Applied to the live profile on 2026-12-15 without a restart, after backing up `config.yaml` to `backups/20261215-opencode-go/` in his profile. A text reply and a `vision_analyze` call on a test image both succeeded through the running gateway on `opencode-go` with `deepseek-v4.1-flash`. The fallback has not been exercised end to end, and a Studio capture has not been tried in Discord yet.

### 2026-12-15 · Add zrok2 tunnel redundancy alongside Cloudflare Quick Tunnels

> *"Cloudflare is limiting the tunnels, which makes it so no one can connect in Rojo. Add zrok2 as a tunnel alternative so Lemon can fall back when one provider is rate-limiting."*

Cloudflare Quick Tunnels hit undocumented provisioning rate limits (error 1015) from the lab's single IP when Lemon opened previews across concurrent Discord threads. `rojo-share` v0.2.0 now supports both `zrok2` and `cloudflared` behind its WebSocket heartbeat proxy, with `--tunnel` fallback orders and error hints naming alternative providers.

- Added a pinned, SHA256-verified `zrok2` (`2.0.12`) binary and `/home/lemon/.zrok2` state directory to `sandbox/Dockerfile` alongside `cloudflared`, and forwarded optional `ROJO_SHARE_TUNNEL` in `sandbox/entrypoint.sh` so SSH sessions inherit the lab's default tunnel order.
- Updated `skills/serve/SKILL.md` to start previews with `--tunnel zrok,cloudflare`, document `--tunnel` switching on rate limits or reachability issues, and keep `Studio URL` examples provider-agnostic.
- Bumped `rojo-share` to `0.2.0` in `skills/create/template/rokit.toml`, and updated `sandbox/README.md` and `CONFIG.md`.

Not yet applied to the live profile or sandbox: the updated `lemon-sandbox` image needs to be published and pulled, the lab still needs a persistent `/home/lemon/.zrok2` volume and one-time `zrok2 enable <token>`, existing games need their `rokit.toml` bumped to `Petri-Hub/rojo-share@0.2.0`, and `serve` needs to be synced to the live Hermes profile.

### 2026-12-14 · Prefer Creator Store assets over custom 3D modelling, and v1 live apply

> *"Neither modelling prompt worked, and 3D assets are a better path. Keep the modelling skill for now, but assets is the right way — we just lose control in general."*

A three-thread experiment on the same camcorder reference (baseline Blender, a 7-section loft method, and Creator Store first) showed that even with reference photos from turn 1, 7-section lofting and 14 minutes of iteration (21 vision checks, 23 patches, $0.08), DeepSeek still missed curved/organic 3D forms. Searching the Creator Store returned three free, script-free, visually inspected options in 2 minutes for $0.02 (issue 61).

- Updated `SOUL.md` (`## Assets`) and `skills/modelling/SKILL.md` so Lemon searches the Creator Store first by default for recognizable props, weapons, vehicles and curved/organic objects, stating the control trade-off plainly. Custom Blender modelling stays available for simple geometric pieces, when nothing suitable exists in the store, or when explicitly requested (with an upfront note that curved/organic custom meshes are unreliable).
- Updated `SOUL.md` (`## Lemon Pairing`) and `CONFIG.md` to reflect that `lemon-pairing` (`Petri-Hub/lemon-pairing` PR #5) now handles both `/pair` and `$pair` through a `post_gateway_admission` hook.
- Recorded the live apply of the earlier `$` / `planning` change (PR #66) and `lemon-pairing` PR #5 on 2026-12-14 (backups in `backups/20261214-dollar-skills/`, old live `skills/plan` removed, all 29 managed skills and `SOUL.md` verified identical, `lemon-pairing` hot-reloaded `gateway_commands` and `hooks` with no gateway restart, and `/planning` registered with no `/plan` collision).

This assets-first update to `SOUL.md` and `modelling` is not yet applied to the live profile or verified in Discord.

### 2026-12-14 · Use $ for skill shortcuts and rename plan to planning

> *"What if in SOUL.md and the controls skill we replace `/` with `$` for skills so they don't collide with Hermes' `/plan`, and rename `plan` to `planning`?"*

Hermes reserves `/plan` for its built-in planning command, so Lemon's `plan` skill was skipped at scan time and never appeared in Discord's `/skill` autocomplete either (issue 62).

- Renamed `plan` to `planning` (mirroring `model` → `modelling`) and added a safe `plan` → `planning` migration to `sync-skills.sh`, so Hermes registers it cleanly and Discord's `/skill` autocomplete can reach it.
- Switched Lemon's workflow shortcuts in `controls` and `feedback` from `/` to `$` (`$create`, `$design`, `$planning`, `$implement`, `$modelling`, `$serve`, `$test`, `$playtest`, `$document`, `$deliver`, `$feedback`), keeping `/` for Hermes and plugin commands (`/pair`, `/stop`, `/new`, etc.).
- Added a rule to `SOUL.md` so Lemon recognizes a leading `$<name>` as a request to load that skill with `skill_view` (treating `$plan` as `planning` and ignoring non-skills like `$100`) and uses `$` when recommending skill shortcuts in chat.
- Updated `CONFIG.md` and the root README's `$create` reference.

Kept prompt-only for now (no Hermes plugin or gateway restart); a deterministic `pre_gateway_dispatch` plugin remains an option later if DeepSeek misses `$` shortcuts in long threads. Not yet applied to the live profile or verified in Discord.

### 2026-12-14 · Playtesting in a paired Studio, and fixes from the Backrooms run

> *"Review the Backrooms session: what went wrong, what the feedbacks say, and fix those issues. He needs to understand what Lemon Pairing is, and we need a playtest skill that explains how it works, when a Studio is connected or not and the playtest rules. Use the real Roblox documentation, and cross it with the failures that already happened. The port needs to come without the trailing slash, with port 443. Back claims with a number, and tell him that messages may be dictated. He needs the cron toolset."*

A 75-turn session (about $1.07 to $1.36 in Langfuse, 3.8 hours of active work) showed that the pairing worked, since Lemon made 154 play start and stop calls and took 106 captures, while his skills still said he could not run Studio. The repeated tool errors (`Edit datamodel is not available in Play mode` in about twelve turns, a stale `studio_id`, blocked input injection, code tested before Rojo had synced, a restarted Play session while the person was testing) all had a documented cause that no skill described.

- Added `studio`, the reference for the nine Studio tools the relay allows and `list_connections`: the DataModel table, the error cookbook, the 60-second limit and what is not reachable. It was written from the Roblox Studio MCP and testing-modes documentation and the relay's allowlist, then crossed with the observed failures.
- Added `playtest`: what Lemon Pairing is and how it differs from the Rojo preview, how to tell whether a Studio is connected (no pairing, paired but closed, several Studios), the routine, and what counts as verified, with numbers instead of impressions.
- `test`, `onboarding` and `controls` no longer say that Lemon cannot play the game. `onboarding` now recommends Lemon Pairing by default in every introduction, as the only way he can play the game and check his work instead of guessing, and walks the person through the four steps (install, enable Studio's MCP server, `/pair`, approve in the app). `controls` lists `/playtest` and `/pair`.
- `serve` now carries what Lemon had patched into his live copy himself (the port next to the URL, checking the sync before a playtest, not deleting files under a live preview), and adds the Address and Port 443 split with no trailing slash, how to read the launch log, expiry in São Paulo time and the operations that kill a Rojo preview (`git switch`, package installs, recursive deletes).
- `create` posts a short line at each long step and retries a busy Open Cloud once.
- `SOUL.md` gains a **Lemon Pairing** section (what it is, why it is the only way he can run the game, how it differs from the Rojo preview, and that he recommends it by default), because a skill is read only when invoked and he has to know this in every conversation; the skills keep the steps and the tools. It also gains two lines: a claim of "works", "clean" or "passed" needs a measurement and the run it came from, and messages may be dictated, so a word that does not fit gets worked out from the thread or asked about before building. The Studio line in Limitations now points to the paired Studio.
- Added `cronjob` to Lemon's Discord and Telegram toolsets (issue 56).

Closed as resolved or duplicate: 31, 36 and 41. Issue 55 closes with this change. Not part of this change: the `/plan` collision (62), modelling of deformed bodies (61), Rojo crashes (59) and screenshot batching (60).

Applied to the live profile on 2026-12-14 after backing up the skills folder, `SOUL.md` and `config.yaml` to `backups/` in his profile. The Hermes container has no `rsync`, so the managed skill folders were replaced from inside it with the same effect as `sync-skills.sh`: each folder removed and extracted in full, which also dropped his own `serve` patches, now carried here, and the stale `Hello.luau` in the `create` template. A diff shows every managed skill and `SOUL.md` identical to the repository. `hermes -p lemon tools enable --platform discord cronjob` and the same for `telegram` added the toolset, and the config differs from the backup only by that entry and a re-sorted list. Hermes lists `playtest` and `studio` as enabled. Still to check in a new thread: that he loads `playtest`, recommends Lemon Pairing and can list his routines.

### 2026-12-14 · Pairing code as a heading

> *"When he sends the message to pair, use Markdown and make the code a level one heading, and if possible make the code a link too, because the code is hard to see in the middle of everything."*

The `/pair` reply buried the code inside a numbered step. Lemon Pairing's plugin (PR #4 in `lemon-pairing`) now sends the code as a level-one heading that links to the companion's loopback page, with the download link named, the manual path kept as a step and the expiry as small subtext. `CONFIG.md` already describes `/pair` as replying with the loopback URL, so it is unchanged; `SOUL.md` and the skills are untouched. The heading and link render are unchecked on Telegram, which is parked.

Applied to the live profile on 2026-12-14 by re-running `hermes -p lemon plugins install Petri-Hub/lemon-pairing/apps/plugin --enable --yes-deps --force` after copying the old plugin folder outside `plugins/`. Hermes hot-reloaded `gateway_commands` and `hooks` without a restart, the plugin stayed enabled, and the installed `build_reply` returns the new message. Not yet seen in Discord.

### 2026-12-09 · Remote Roblox Studio pairing

> *"Add the Lemon Pairing plugin and Studio MCP server to Lemon's profile so a Discord thread can pair with remote Roblox Studio instances for playtesting."*

- Added the `studio` Streamable HTTP MCP server pointing at `http://lemon-pairing:8080/mcp` over the lab Docker network with `Authorization: Bearer ${LEMON_PAIRING_RELAY_TOKEN}`, and enabled the `studio` toolset on Discord and Telegram.
- Added the `lemon-pairing` plugin (`Petri-Hub/lemon-pairing/apps/plugin`), which registers `/pair` to mint one-time pairing codes and stamps `_bridge` from Hermes' session context onto every `mcp__studio__*` call.
- Added `LEMON_PAIRING_RELAY_URL` and `LEMON_PAIRING_RELAY_TOKEN` placeholders to `.env.example`, and marked remote Roblox Studio pairing complete on the root README roadmap.

Applied to the live profile on 2026-12-09 after backing up `.env` and `config.yaml`: replaced the earlier experimental `studio-test/pipe.py` entry with `http://lemon-pairing:8080/mcp`, copied `LEMON_PAIRING_RELAY_TOKEN` blind from the relay's `.env` alongside `LEMON_PAIRING_RELAY_URL`, and installed `Petri-Hub/lemon-pairing/apps/plugin` (the gateway hot-reloaded `gateway_commands` and `hooks` without a container restart). Verified live: `hermes -p lemon mcp test studio` connected and discovered `list_connections`, `/pair` minted a one-time code from the relay under Lemon's multiplexed profile secret scope, and the `pre_tool_call` hook blocked unstamped calls and overwrote a forged `_bridge`. `SOUL.md` and the `onboarding`/`test` skills remain unchanged until a real Roblox Studio companion pairs end to end.

### 2026-11-10 · Architecture skills and a feature-based template

> *"We need an architecture skill that Lemon reads when planning and when implementing, so one feature, like stamina, can connect to others, like combat, instead of becoming spaghetti. Also split the modelling skill, and review every skill description."*

Lemon's own `roblox-architecture` skill, written during the hack-and-slash session and living only in the lab container, is replaced by three skills in this repository: `architecture` (owners, public surfaces, the patterns that make features compose, and when to read it), `architecture-rojo` (file layout, `require` paths, signals, the checks and a tested five-feature example) and `architecture-netcode` (server and client responsibilities). `plan` and `implement` now call `architecture`, `document` keeps the feature table in the game's `AGENTS.md` current and `test` runs `make check-architecture`.

`create`'s template now organizes features as `<family>/<feature>` folders directly inside `src/server`, `src/client` and `src/shared`, so Rojo maps those three folders as they are and adding a feature needs no project-file change. It also adds the `sleitnick/signal` Wally package, a `core/characters` feature, bootstrap scripts that start every feature, an `AGENTS.md` code map at the game's root (so `docs/` stays free for real documentation), and a Python checker (`architecture.toml`, `scripts/architecture/`). The checker resolves every `require` against the tree Rojo builds and enforces import rules, the line limit, shared-code purity and feature cycles. Its 20 self-tests pass; the template and example pass StyLua, Selene and `rojo build`. Luau type-checking and the Jest specs were not run.

`modelling` is now an entry skill with `modelling-blender` and `modelling-roblox`, so a model that never goes into the game no longer loads the Roblox pipeline. Its references moved with their skills. Every skill description now fits Hermes' 60-character skill index; before, all 22 repository skills were longer than the index shows. `sync-skills.sh` now syncs every folder in `skills/` instead of a hand-kept list, so a new skill deploys without editing the script.

Not applied to the live agent yet: run `sync-skills.sh`, then delete the container's own `roblox-architecture` skill. The tracked `SOUL.md` is unchanged.

### 2026-11-10 · Separate agents in Langfuse

> *"Configure environments using the same names of each agent."*

Lemon sends traces to the shared Hermes project with the `lemon` environment. The official catalog plugin replaced the bundled integration; the lab's full-content capture applies to every enabled profile. A test generation reached Langfuse with its environment and session ID. Existing traces keep their previous environment.

### 2026-11-07 · Turn time in the footer

> *"Cara vamos botar latency por favor."*

The footer on Lemon's final replies now shows the turn's duration after the context percentage, for example `11% · 1m05s`. Hermes' footer has no reasoning-effort field; its fields are `model`, `context_pct`, `latency`, `served_model` and `cwd`.

Applied to the live profile with `hermes -p lemon config set`, after a config backup. The footer builder renders `11% · 1m05s` from the live config for Discord.

### 2026-11-07 · Short tool lines in Discord

> *"Vamos desativar o Verbose, pode deixar sei lá, 10 caracteres de preview ou algo do tipo por favor."*

`display.tool_progress: verbose` printed every tool call's full arguments under its name, so a `write_file` or `execute_code` line carried the whole file or script into the thread. The mode is now `all` with `display.tool_preview_length: 10`: each call is one line, such as `💻 terminal: "make te..."`. Hermes has no mode that shows only the tool's name.

Applied to the live profile with `hermes -p lemon config set`, after a config backup. The display resolver returns `tool_progress: all` and `tool_preview_length: 10` for Discord, and Hermes reads these per turn, so no restart was done.

### 2026-11-07 · Session ID in feedback issues

> *"We 100% need the Session ID in the feedback skill."*

Petri wanted each feedback issue to point to the Langfuse session of the conversation it came from. Hermes groups Langfuse traces by the session's own ID, but Lemon had no way to read it: his terminal runs in the sandbox over SSH, which doesn't receive `HERMES_SESSION_ID`, and the `/feedback` shortcut fills a skill's `${HERMES_SESSION_ID}` placeholder with the gateway's routing key for the chat, not the session ID.

- Added a small `session-id` skill whose only content is the placeholder. When Lemon loads it with the `skill_view` tool, Hermes fills in the real session ID.
- `feedback` now tells him to load it first and to write the ID in a Session section of every issue, or "unknown" when it isn't available. The ID is an opaque identifier, not a link, so it exposes nothing about the private Langfuse.
- `sync-skills.sh` now manages `session-id`.

Checked: Hermes' own substitution fills the placeholder with a session ID, and leaves it untouched when there is none. Applied to the live profile on 2026-11-07 by copying the two skills, after a backup of the old `feedback`; Hermes loads `session-id` from the live profile and fills the placeholder. The user confirmed the feedback flow was verified in Discord.

### 2026-11-07 · Start new games with /create

> *"We need something so that Lemon doesn't work in the roblox-with-swe project anymore, and we need a new /create skill that scaffolds a new game: a copy of roblox-with-swe without the CI, since the GitHub repository doesn't exist yet, and without the README, kept bare but with the available flows like testing, and a project name."*

- Added the `create` skill. It carries a bare game template (Rojo project with a baseplate, a server and a client script, one shared module and one Jest spec, plus Rokit, Wally, StyLua, Selene, the Makefile and the Studio Jest scripts) without a README, license, CI or publishing. Lemon copies it from the skill files Hermes syncs into his sandbox, fills in the project name, installs the tools, runs the checks and makes it a local Git repository on `main` with no remote. The template was checked in his sandbox: format, lint, build and the Jest test on Open Cloud passed.
- Local games are delivered without a pull request: after the group's acceptance and the full local checks, Lemon merges the thread's branch into the game's local `main`. `deliver`, `test`, the soul and the GitHub App notes say so.
- Retired roblox-with-swe. Its checkout stays in his workspace as a reference, but his soul says not to change it or open pull requests there. `install`, `serve` and `test` now describe any game project, and `controls` and `implement` point to `/create`.
- `sync-skills.sh` now manages `create`.

Before this change, the game was reset to an empty project in roblox-with-swe and the nine old thread worktrees in his workspace were removed; their branches were saved as a Git bundle outside the lab.

Applied to the live agent on 2026-11-07: the soul and the managed skills were copied into his profile, and the next `/new` session picks them up. No restart was needed.

### 2026-11-07 · Show drafts early and work in stages

> *"I prefer to have a draft of what he's doing than making him work for 20 minutes to get a poor result that was misdirected. He needs to produce a medium result in a short time, so the people collaborating with him can steer the style and the game design."*

Langfuse traces from 2 to 7 November showed the pattern: the group saw a single prop's first render after 6 to 12 minutes and a feature's first preview after 14 to 18, while Lemon rendered, inspected and tested in silence. Most corrections were about shape and arrived after a full build, so each one cost a rebuild.

- Added a Working rhythm to his soul: coarse-to-fine stages that end the turn with something to see, up to three questions about look, feel or scope, tool-call budgets before the first stop, short progress lines while he works, checks sized to the stage and rules against invented results. "Direto" in a request, or clearly technical work, skips the stops.
- He merges only after someone in the thread says the change is finished for now, asked in plain words. Passing checks no longer count as acceptance.
- Rewrote `implement` around a rough playable version first, with a short search instead of a search-first phase, and the full checks at the finish. Dropped its note that modelling was future work.
- `modelling` starts with two or three silhouette blockouts and moves FBX checks and textures to later stages. `rendering` drafts at 16 to 32 samples and 50% resolution. `texture` does one search round. `test` runs quick checks during feedback rounds. `deliver`, `plan` and `controls` match.
- Turned off Hermes' task-completion, tool-use and execution guidance blocks, whose "keep calling tools until complete and verified" rules drove the silent runs; the soul keeps their useful parts. Turned off background skill reviews. Added a 15-minute run budget that asks him to wrap up without cutting the turn.

Applied live without restarting the gateway. The live soul matches this branch byte for byte, including the Modal-only rendering rules from the earlier preview fix, and the twelve changed skills match the repository and show as enabled. The five settings above are in Lemon's live `config.yaml` and nothing else changed there. The sync replaced skill text Lemon's background reviews had added: the gzipped-download note in `assets-search`, the Opus audio note in `assets-answering`, the scale and 403 notes in the `modelling` references, the `serve` duration flag and a self-made `modelling/outline-mesh-modelling` skill. Backups of the old soul, config and skill directories are in the live profile's `backups/pre-iterative-loop-2026-11-07`. Hermes reads soul and settings when a session's agent is built and reuses it until it has been idle for an hour, so the change shows in a new session (`/new`), not in running threads. Still to check in Discord: that a new session shows a first draft within a few minutes, stops with up to three questions and does not merge before the group says it is finished.

### 2026-11-07 · Rename the modelling shortcut

Renamed Lemon's `model` skill to `modelling`, so `/modelling` can select it without colliding with Hermes' `/model` command. Updated the skill routing, controls and sync helper. Renamed the live skill without restarting, preserved its additional files and confirmed Hermes lists `modelling` as enabled.

### 2026-11-07 · Record feedback for triage

Added a `feedback` skill that records positive, negative or mixed feedback as an issue in the public Pepper repository. The issue preserves the reporter's words and separates observed behavior, inferred expectations and possible causes. Lemon's GitHub App can access Pepper, and the repository's issue feature is enabled. Applied the skill and controls live without a restart and corrected the App skill's repository scope. A Discord `/feedback` test created an issue under Lemon's bot identity and returned its link.

### 2026-11-07 · Keep every Blender render on Modal

Clarified that previews and iterations use Modal because the lab has no GPU and local renders are slow. Removed conflicting local-render examples, authorized the configured bounded Modal workflow in Lemon's instructions, and shortened first-concept iteration before group feedback. Modeling and FBX export remain in the SSH workspace. Applied the prompt and skill changes live without restarting, preserving an unrelated live FBX note; a fresh conversation still needs to verify the behavior.

### 2026-11-07 · Link the rendering image to Pepper

Added the source repository label to the rendering image so GitHub Packages can associate it with Pepper. After GHCR denied the first publish, the labeled image published successfully and was publicly accessible. A render through Lemon's SSH sandbox used the published image and a T4 successfully.

### 2026-11-06 · Render Blender previews on Modal

Added a `rendering` skill for planning and reviewing previews, a `rendering-in-modal` skill for single-use T4 Cycles renders, and a separate `lemon-render` image. The SSH sandbox installs the Modal client and requires its token pair at startup. FBX export stays local. Pull requests build both images without publishing; the rendering image publishes on main. A small T4 render passed using the prepared Dockerfile; the setup has not been applied or verified on the live agent.

### 2026-11-06 · Configure the Assets MCP owner

> *"Replace the MCP for Lemon and configure the values."*

Updated the sandbox to Assets MCP 0.4.0 and supplied its required owner settings to SSH sessions. The modelling skill uses the configured owner instead of passing creator parameters to the upload tool.

### 2026-11-06 · Add modelling and texture skills

> *"Rename the skill from /model-3d to /model and create a PR with the /texture skills and the 3D model ones."*

Added `model` and the texture search and presentation skills to Lemon's profile. The modelling workflow uses Blender and the sandbox's Roblox Assets MCP to export and upload assets; Studio visual and gameplay checks still need a human.

Installed the five skills and the modelling references in Lemon's live profile without restarting the gateway. Their files matched this repository and Hermes listed them as enabled. `/model` is reserved by Hermes, so the explicit skill command is `/skill model`; a Discord conversation still needs to verify the workflow.

### 2026-11-06 · Add Blender to Lemon's sandbox image

> *"Focus on the Blender integration in his Dockerfile."*

Installed Blender and NumPy from Debian's packages in the sandbox image. Blender's Python provides `bpy` to scripts run in background mode, and NumPy is needed by its FBX exporter.

### 2026-11-06 · Update Roblox Assets MCP

> *"Update the agent with the new version of the MCP."*

Pinned Roblox Assets MCP 0.3.0 in the sandbox image. It adds uploads and asset lifecycle management alongside search and delivery. Uploading an asset is separate from publishing a Creator Store listing.

### 2026-11-06 · Run Roblox Assets MCP in Lemon's sandbox

> *"Reshape the integration so that it attempts to run via SSH, instead of in the Hermes container."*

Moved the MCP process and its credential into the sandbox and configured Hermes to connect over SSH. The image uses Debian Trixie and installs the pinned MCP in a Python virtual environment. The lab supplies the required key to SSH sessions. Live deployment and the MCP connection still need verification; asset uploads remain separate work.

### 2026-11-06 · Apply Lemon's controls skill

> *"Open a PR, merge it, and apply it to the agent."*

Installed the controls skill in Lemon's live profile without restarting the gateway. The installed file matched the repository and Hermes listed the skill as enabled; its Discord command and presentation have not yet been tested in a conversation.

### 2026-11-06 · Draft a controls skill for Lemon

> *"Explain the useful skills and Hermes commands that give collaborators more control over Lemon."*

Added a controls skill that teaches direct skill shortcuts and session commands through focused explanations and examples. Registered it in the profile and skill sync helper. The draft has not been applied or verified in the live profile.

### 2026-11-06 · Apply the design and planning skills

> *"Apply those two new skills into Lemon."*

Backed up the existing design skill and installed the reviewed design and planning skill files in Lemon's live profile without restarting the gateway. Both files matched the repository and Hermes listed both skills as enabled. The planning skill's Markdown attachment and Discord preview have not yet been verified end to end.

### 2026-11-06 · Draft a planning skill for Lemon

> *"Create a planning skill with a Markdown plan attached in chat and enough technical detail for Lemon to continue after compaction."*

Added a planning skill that keeps a readable group plan and a linked implementation handoff in the thread's scratchpad. The group plan is sent with a Hermes attachment directive; the technical plan records inspected files, decisions and verification. Registered the skill in the profile and sync helper. The draft has not been applied or tested with the live agent, and Markdown attachment delivery from the SSH sandbox remains to be verified.

### 2026-11-06 · Draft Lemon's game design skill

> *"Combine the best parts of those skills so Lemon can think critically about game design and help the group make the game."*

Expanded the design skill with player experience, core loops, game feel, meaningful choices, challenge, accessibility, progression, replayability, retention and playtesting. It guides Lemon to explain tradeoffs and challenge assumptions without taking creative decisions away from the group. The draft has not been applied or tested with the live agent.

### 2026-11-05 · Use a smaller context window

> *"150k max token limit, and ~85% or so it compresses?"*

Set Lemon's working context window to 150,000 tokens and the compression threshold to 85% of the usable input budget. The reply footer now measures usage against that working window.

### 2026-11-05 · Show context usage in replies

> *"Enable it please."*

Enabled the runtime footer with the context-window percentage on final replies, so the group can see how much context Lemon's last model call used.

### 2026-11-04 · Reduce token usage

> *"Threshold, i think you can place 150k, change this in a PR for pepper, commit and push, apply to the live agent and restart (If necessary)."*

Set reasoning effort to low and the context compression trigger to 150,000 tokens to reduce reasoning and repeated context in long conversations.

### 2026-11-04 · Give Lemon the text-to-speech tool

> *"We've just configured OpenAI Voice for him, and he started searching for Edge TTS. Shouldn't he use ballad?"*

Added the `tts` toolset to Lemon's Discord and Telegram tool lists. The voice block configured `text_to_speech`, but the explicit platform lists replace Hermes' default bundle, which is where the tool lives, so Lemon had no way to speak and tried to assemble audio with Edge TTS in his sandbox. The live profile received the same change; Hermes re-resolves platform toolsets every turn, and the resolved Discord set now includes `tts`.

### 2026-11-04 · Telegram, voice, quieter output, and implement skill

> *"Connect him to Telegram, configure GPT transcribe + voice, remove the verbose output, and update the implement skill."*

Added Telegram as a second platform (`TELEGRAM_BOT_TOKEN`, `TELEGRAM_ALLOWED_USERS`), with reactions enabled so the group gets visual feedback while Lemon works. Added OpenAI Whisper STT fixed to Portuguese and OpenAI TTS, using a separate `VOICE_TOOLS_OPENAI_KEY` credential so the voice key stays decoupled from future model changes. Turned `show_reasoning` and `tool_progress` both off — the group wants clean replies, not traces.

Rewrote the `implement` skill from scratch based on the design brief recorded in `LEMON_IMPLEMENTATION_WORKFLOW.md`: the skill now follows a five-stage loop (intake → look-before-you-build → build → preview-and-iterate → finish), forbids direct delivery to staging, and lists explicit failure modes. The new version was applied to the live agent without a restart; a `/reload-skills` in Lemon's session picks it up.

The other configurations require supplying the Telegram bot token and OpenAI key via 1Password and setting them in the live profile.

### 2026-11-04 · Mark reviewed skills

> *"Mark the assets-search, assets-answering, install, and onboarding skills as confirmed."*

Marked those four skills as confirmed in Lemon's profile so their review status is visible alongside the skill list.

### 2026-11-04 · Keep Lemon's development skills with his profile

> *"I'm thinking of giving the agent skills to Lemon only. Can you bring them here?"*

Moved the seven development skills from roblox-with-swe into Lemon's profile and added them to the skill sync. The setup, preview and test instructions still describe that game. The game repository removes its copies in a separate pull request.

### 2026-11-03 · Remove the separate audio skill

> *"I think we can delete this skill."*

Removed Lemon's Hermes-managed `roblox-audio-assets` skill and its inspection script. The shared asset skills cover searching and presenting audio, with ffprobe available in the sandbox.

### 2026-11-03 · Send audio previews in Discord

> *"He didn't send me the audio in the chat, and I think ffmpeg was missing from his container."*

Added FFmpeg and ffprobe to the sandbox image and installed them in the running sandbox without a restart. The asset presentation skill now explains how to unpack and attach audio, and Lemon's Hermes-managed audio skill no longer forbids attachments. A downloaded Roblox audio file was successfully decoded and inspected in the sandbox; sending attachments in Discord still needs a live test. The image must be rebuilt and deployed to retain FFmpeg after container recreation.

### 2026-11-03 · Make asset options easier to recognize

> *"The users don't care about IDs. Keep the title in bold and the description, and make the preview look like a bookmark with the name and a large letter."*

Asset replies use linked names instead of separate IDs. One gallery helper turns one to eight thumbnails into cards with muted red name headers, large letters, rounded corners and transparent gaps, with long names truncated. It can mark suitable options with a “Favorita do Lemon” badge, show missing previews and display fonts as a vertical list or on dark cards. Audio is presented as playable attachments when available, with duration when known. The skills, SOUL and helper were applied live without restarting; the sandbox rendered a font list and missing preview, while the Discord audio flow still needs testing. The updated sandbox image must be deployed to preserve the helper across recreation.

### 2026-11-03 · Keep shared skills with Lemon's profile

> *"Keep a skills folder at the side of sandbox. These are hard-replaced files."*

Added the shared asset search, asset presentation and onboarding skills to this repository. Applying them replaces the matching live skill directories, including Lemon's edits; other skills stay with Hermes. The sandbox image supplies Pillow and the labeling helper. Project-specific skills live in the game repository. The skills, image and SOUL have not been applied or verified live.

### 2026-11-03 · Give Lemon a foundation for collaboration

> *"Think about his SOUL, what lives there, what lives in project skills, and how to make his environment understandable."*

Rewrote Lemon's SOUL around his Discord collaboration, thread-owned worktrees, previews, coding, assets and project knowledge. Lemon merges his own pull requests after required checks pass, without a code review, and defaults to Brazilian Portuguese when the conversation language is unclear. He uses Git and the workspace layout directly to manage worktrees; a dedicated workspace CLI is deferred. Detailed project procedures belong in the project skills. Skill discovery and the complete workflow still need live verification. The running profile has not been changed.

### 2026-11-03 · Require test settings at sandbox startup

> *"Make it wipe old data, and you can fail if some of those keys are missing."*

The entrypoint replaces `/etc/environment` with the three Open Cloud test settings and stops startup if any are missing or empty. The revised image has not been applied to the live sandbox.

### 2026-11-03 · Install sandbox tools directly

> *"Let's use the direct version without Mise. Can we keep the SSH config inside the Dockerfile?"*

The image installs pinned and checksum-verified releases of Rokit and `cloudflared` directly. Rokit continues to manage each Roblox project's own tools. The Dockerfile also writes the SSH server settings, replacing the separate configuration file. The revised image has not been applied to the live sandbox.

An SSH connection to the local test container showed that direct commands did not inherit the Rokit shims on `PATH`; the SSH configuration now supplies that path to sessions.

### 2026-11-03 · Remove the GitHub CLI

> *"He can't use the GitHub skill, we've tested it in the past. Let's remove GH; this is noise."*

Removed `gh` from the sandbox image. Lemon's GitHub App authentication skill uses its token helper, Git and the GitHub API instead. The updated image has not yet been applied to the live sandbox.

### 2026-11-03 · Remove zrok from the sandbox image

> *"Drop ZROK 100%. We're going to use only Cloudflare Quick Tunnels."*

Removed zrok's binary, version pins and state directory from the image, and removed its setup instructions. Rojo Share uses Cloudflare Quick Tunnels through `cloudflared`. The revised image has not been deployed to the live sandbox.

### 2026-11-03 · Give the workspace a starting layout

> *"The Dockerfile, in its base, should create the tree structure."*

The sandbox entrypoint creates `scratchpad`, `tools`, `projects` and `sessions` inside the persistent workspace as the Lemon user. It runs after the lab's bind mount is in place and leaves existing files and directories alone. Existing checkouts are not moved. The updated image has not yet been applied to the live sandbox.

### 2026-11-03 · Clean up the profile prose and test claim

> *"He can perform automated tests using OCALE. Tripwire is out of scope for now, not planned. Make a general passthrough through the files."*

Shortened `CONFIG.md` to focus on current choices and added Lemon's OCALE test capability to it and `SOUL.md`. Removed Tripwire from the pending list and README references. Configuration values and the live agent were not changed as part of this documentation PR; the proposed soul must be applied and verified before merge.

### 2026-11-02 · Turn off Lemon's built-in memory

> *"Let's deactivate both. We're still setting him up."*

Set `memory.memory_enabled` and `memory.user_profile_enabled` to `false` and removed `memory` from his Discord toolsets. Hermes no longer injects his `MEMORY.md` or `USER.md` into new sessions or offers the built-in memory tool. Their private files were kept so Petri can review them later. This does not change Lemon's skills or skill management.

Applied to the live Lemon profile without restarting the shared gateway. The runtime reported both memory flags off and no Discord memory tool; `skills_list`, `skill_view` and `skill_manage` remained available. Both memory files were still present on disk.

### 2026-11-02 · Curate Lemon's skill index

> *"Keep the creative, research, document and coding skills we selected, including competitor-news-monitor, but remove TDD and the unrelated bundled skills."*

Disabled 31 installed skills across Lemon's profile. His 24 active skills still include the local GitHub App and code execution workflows, plus diagrams, ASCII video, human writing, YouTube content, document formats, maps, code inspection and simplification, debugging, and competitor monitoring. The disabled skills remain installed and can be enabled later. This trims the always-present skill index and avoids loading unrelated procedures for loosely matching requests.

Applied to Lemon's live profile after backing up its configuration, without restarting the shared gateway. `hermes -p lemon skills list --enabled-only` showed exactly 24 skills, and the prompt builder included `competitor-news-monitor` and `code-execution-sandbox` while excluding TDD, Baoyu and the Teams skill. This Hermes version's generic config CLI warns that `skills.disabled` is an unknown key, but its skill resolver and prompt builder honor the value.

### 2026-11-02 · Show full code in Discord progress

> *"Code execution works, but the code shown in Discord still looks cut off."*

`display.tool_progress: verbose` showed full terminal commands, but Discord's default 40-character `tool_preview_length` still shortened `execute_code` arguments. Lemon's Discord display override now sets that length to `0`, leaving the tool call preview uncapped; Discord can split a long progress message at its own message limit. The code execution itself was already running in full.

### 2026-11-02 · Skills and code execution in Discord

> *"Every agent needs skills and skill_manage. Add code_execution for Lemon, and remove session search from all three."*

Lemon's Discord list now includes `skills` and `code_execution`. He can load and manage his own skills and script repeated web, file and terminal calls in his SSH sandbox; `execute_code` does not call Roblox Assets MCP. `agent.disabled_toolsets: [session_search]` also removes conversation search from scheduled runs and CLI sessions, where Hermes' defaults would otherwise provide it.

### 2026-11-02 · Checkpoints out of all three profiles

> *"Remove those checkpoints as they don't make sense."*

The snapshots never ran. Hermes skips them when the file tools work through a container backend, which covers Pepper's and Mint's Modal sandboxes and Lemon's SSH one alike, so there was no restore point to keep. The three sections are gone, `checkpoints.enabled` is unset on the live profiles, and the roadmap no longer lists them.

### 2026-11-02 · The settings Pepper and Mint already had

> *"Lemon needs the configuration the other two already have: medium reasoning, a 500-turn cap, São Paulo time, cron replies without wrappers, checkpoints and gateway shutdown warnings. Oh, and show his thinking for now — and turn on his verbosity so I can see more of the commands he runs in Discord."*

DeepSeek Flash accepts four reasoning levels, and `agent.reasoning_effort: medium` now asks for the middle one instead of Hermes' own default. `agent.max_turns: 500` caps a single message at 500 steps; Hermes runs without a limit otherwise. `timezone: America/Sao_Paulo` puts scheduled work on the group's clock.

`display.show_reasoning: true` keeps his thinking on screen for now; Discord hides it by default. `display.tool_progress: verbose` prints each command in full, in a code block, where Discord's default `all` mode keeps a 40-character one-line preview. `cron.wrap_response: false` delivers a scheduled reply without Hermes' title, job ID, separator and footer.

Gateway restart notices stay enabled, which is Hermes' default and the opposite of Mint's choice. A running task's chat gets the shutdown warning. Lemon's home channel is the same Discord channel as Pepper's, where a default Discord delivery lands; this Hermes version's home-channel broadcast and restart notice read the default profile, so they do not reach his home on their own.

Applied to the live profile with `hermes -p lemon config set`, after a config backup, then the shared gateway was restarted. Six platform connections came back, the values read back from the file, and the display resolver returns `show_reasoning: true` with `tool_progress: verbose` for Discord. No message was sent to Discord just to watch it render.

### 2026-11-02 · zrok out of the pending list

> *"Remove ZROK from the Not connected yet, we will drop from his Dockerfile in a moment."*

Removed zrok from Lemon's pending connections and from the workspace description, and dropped the roadmap item that still planned to evaluate it. His image installs `zrok2` until the separate Dockerfile change removes it.

### 2026-11-02 · Capture full Langfuse context

> *"Listen, we're only using 'metadata'? I need full context."*

The bundled plugin reads capture mode and payload limits from the shared gateway environment, not Lemon's profile `.env`. The earlier profile-only `metadata` setting therefore did not control the running plugin; with no gateway setting, the plugin used its `sanitized` default. Removed that misleading profile variable and set raw `full` capture in the lab's Hermes Compose service, with larger per-field and nesting limits. This sends prompts, replies and tool payloads without secret redaction; the plugin still truncates very long content, limits collections to 50 items and summarizes large file reads. Only Lemon enables the plugin today, but another enabled profile in the same gateway would inherit these capture settings.

After the lab PR merged, Hermes was recreated from the same image with the same data mount. All three profiles came back, the Langfuse SDK remained available and all three lab patches reapplied. A Lemon test turn completed; Petri saw its marker in the Langfuse generation and `capture_mode: full` on the trace.

### 2026-11-02 · Prepare Langfuse tracing

> *"Create the skeleton of things here. I'm going to create the API key on a Hermes project. Consider for now only a PR."*

Added Lemon's Langfuse key names, US Cloud URL and metadata-only capture choice to the public environment example. His profile specifies the bundled `observability/langfuse` plugin used by the live Hermes version, with a Lemon-specific Ingestion key in the shared Hermes project; a future Hermes update migrates it to the official catalog plugin. The Langfuse 4.x SDK is installed in Hermes' durable package target, the credentials are in Lemon's private live profile, and the plugin is enabled there. After Petri confirmed the interruption, the shared gateway restarted, all three profiles came back, and a Lemon test turn produced a trace Petri saw in Langfuse. The key received HTTP 403 when used to read observations, consistent with its ingestion-only scope.

### 2026-11-01 · Prepare zrok in Lemon's image

> *"Create an image with ZROK2 installed, start the container, run some commands there and enable it."*

Added a pinned zrok2 binary to Lemon's image. The lab still needs a persistent mount for his zrok environment before the updated container can be enabled with the account token from 1Password; no token or enabled state is in the image. Starting a Rojo share from a Discord thread is still separate work.

### 2026-11-01 · A key the tests can reach

> *"I think we shouldn't base ourselves on .env, should us? Shouldn't we bind this API key in the environment or something?"*

Right, and it is bound in the environment instead. A `.env` inside the checkout would have put a copy of the key in the repository, in the snapshot and one `git add -A` away from a commit. The lab sets it once in the sandbox's ignored `.env`, and compose passes it to the container as `JEST_ROBLOX_*`, which the game's Makefile already exports — so the checkout needs nothing.

It reached nothing at first. An SSH session does not inherit the container's environment, and Lemon searched everywhere for a key that was never in his shell; the tests had only ever run through `docker exec`. The entrypoint now writes the three variables into `/etc/environment`, which `pam_env` reads, so his own commands see them too.

### 2026-11-01 · Tools for the work, not just a shell

> *"I've noticed he ran loads of shell commands, I think it was creating friction for him."*

His first real session was nineteen shell calls. Six were only looking around, `cat` read the files and heredocs wrote them, and `curl` piped through `python3` opened the pull request.

He now has Hermes' file tools on Discord. They run as shell commands through his SSH backend, so they edit the game's files inside his sandbox rather than the container Hermes runs in. His image gained `gh`, `ripgrep` and `jq`; `gh` still has no App authentication of its own, so the minting skill stays, but a pull request is one command instead of a hand-built JSON body.

### 2026-11-01 · His own GitHub identity

> *App ID: 5568797 / Key is at Downloads. / Installation ID: 177566137.*

Lemon now works on GitHub as `lemon-podcast-3-0-s-bot[bot]`, installed on `Petri-Hub/roblox-with-swe` alone, with write on contents, pull requests, issues, actions and workflows. The key lives in the lab's `secrets/` and reaches his profile home, from where Hermes carries it into his sandbox; the mount was the only reason the container needed recreating.

His `github-app-auth` skill is his own copy rather than Pepper's: his App and installation IDs, his bot name and noreply address, and the rules that fit one repository — branch from `staging`, which is the default branch, and leave merging to Petri. Its minting script was rewritten to sign with `openssl`, because his sandbox has neither PyJWT nor `cryptography`; a bare `python3` runs it now. His `SOUL.md` says he can branch, commit and open pull requests, and cannot run the game's automated tests or publish.

Also: his avatar was 2.7 MB at 2048×2048, over Discord's image limit, and is now 399 KB at 1024×1024.

### 2026-11-01 · Workspace and terminal live

> *I've merged the 'lab' PR, and the Restic password is in my clipboard. SSH keys were generated at ~/.ssh/personal. I think you can start leveraging things.*

Lemon's container now runs in the lab and his terminal reaches it. The image published earlier is pulled as `lemon-sandbox` on the lab network with no host port; his workspace and the container's SSH host key persist, and the new `restic-lemon-sandbox` job initialized its repository and took a first snapshot with the password from the clipboard. Only the toolchain output each project regenerates is left out of the snapshot.

His terminal uses Hermes' SSH backend, configured in `config.yaml` rather than `.env` because that file is for credentials: `lemon-sandbox`, user `lemon`, key in his profile directory, starting in `/home/lemon/workspace`. The `terminal` toolset is now enabled on Discord, and his `SOUL.md` says what he can and cannot do with it. The game's repository is checked out in the workspace, where `rokit install`, `wally install`, `make format-check`, `make lint` and `make build` all passed. Pull requests, automated game tests and publishing still need the GitHub App and Roblox credentials.

### 2026-11-01 · Persistent Roblox development image prepared

> *Create a reusable image for Lemon's Roblox projects, using roblox-with-swe to check its toolchain, and leave GitHub integration for later.*

Added an SSH-ready Docker image and a publishing workflow. The image contains Git, Make, pre-commit and Rokit; projects with Rokit manifests install their own pinned tools. SSH host keys stay outside the image for a persistent lab container. Format, lint and build checks were verified with roblox-with-swe. Open Cloud tests still need runtime credentials; Studio tests remain on a tester's machine. The image is not yet connected to Lemon's live Hermes profile.

### 2026-11-01 · Roblox Assets MCP connected

> *The Discord is working, reply is OK. Tracking is done. Can you wire my Roblox Assets MCP?*

Added the Roblox Open Cloud key to Lemon's ignored local and live profile environments, connected `roblox-assets-mcp` through `uvx`, and enabled its three tools on Discord. The server started and discovered all three tools. Lemon can find and inspect assets; importing them into the game still needs his isolated workspace. The roadmap now records Discord replies and Wakapi tracking as done.

### 2026-11-01 · Lemon's Wakapi card

> *Add the Wakapi tracking of Lemon in the README.md, exactly like the ones from the other agents.*

Added a Lemon card beside Pepper and Mint, and extended the nightly GitHub Actions workflow to refresh it from his own Wakapi account.

### 2026-11-01 · Lemon connected to DeepSeek and Discord

> *The API key for DeepSeek is at my clipboard.*

Created Lemon's live Hermes profile with DeepSeek Flash, his minimal SOUL and his own Discord bot credentials. Hermes connected the Discord adapter without restarting Pepper or Mint, and a one-shot model reply succeeded. Lemon has general research, planning and memory tools; local terminal and file access are held until he has an isolated workspace. The lab's `wakapi-lemon` reporter is also running with his own Wakapi user. A human reply in the Discord server remains to be checked.

### 2026-11-01 · First chat profile

> *The API key for DeepSeek is at my clipboard.*

Selected DeepSeek Flash for Lemon's initial Discord conversations and saved the key in his gitignored local `.env`. Added a minimal SOUL and profile configuration. Hermes' general tools remain available; Roblox-specific MCP servers and engineering setup remain on the roadmap.

### 2026-11-01 · Discord bot credentials prepared locally

> *These are the allowed users for the bot. The bot token is on my clipboard.*

Saved the 18 allowed user IDs and the supplied bot token in Lemon's gitignored local `.env`. The token was accepted by Discord for the Lemon bot. His live Hermes profile has not been created yet.

### 2026-11-01 · Lemon V1 avatar

> *The Lemon V1 avatar is in my Downloads folder; pick it.*

Added the supplied image as `avatar.png` for Lemon's profile, preserving its square composition. His Discord bot still needs the same image uploaded in the Developer Portal.

### 2026-11-01 · Prepare Lemon's first conversation

> *This agent will be called Lemon. Configure him so we can at least talk to him in Discord, with DeepSeek, before the Roblox tools and specialized prompt.*

Prepared placeholders for Lemon's own DeepSeek API key, Discord bot token and initial user allowlist. The repository roadmap now separates his first conversation from the later Roblox engineering connections. No live Hermes profile or Discord bot has been configured yet.
