# 🍋 Lemon

> Lemon helps a Discord group build Roblox games. He speaks plainly with coders and non-coders, researches ideas and assets, and works on the game's code in his own SSH workspace. Muse Ember powers his replies, through OpenCode Go. He carries each job all the way through before reporting it, and merges a change once the group says it is finished.

## 💬 Platforms

<table>
  <tr>
    <td align="center" width="96"><img src="https://cdn.simpleicons.org/discord" width="48" height="48" alt="Discord" /><br>Discord</td>
    <td align="center" width="96"><img src="https://cdn.simpleicons.org/telegram" width="48" height="48" alt="Telegram" /><br>Telegram</td>
  </tr>
</table>

## Configuration

### 🧠 Model

Muse Ember 1.1 on an OpenCode Go subscription gives Lemon's Discord conversations and coding work a flat monthly price with usage limits, instead of per-token billing. His `OPENCODE_GO_API_KEY` stays in his private profile. The model is newer than the Hermes he runs on, so `supports_vision` tells Hermes it can see; without it, images would reach him as another model's description of them. Go rejects images inside tool results, so a tool-image spill patch moves them into a user message and renders and screenshots reach him as images; the lab tracks it as [`hermes-vision-spill.patch`](https://github.com/Petri-Hub/lab/blob/main/services/apps/hermes/configuration/patches/hermes-vision-spill.patch).

```yaml
model:
  provider: opencode-go
  default: muse-ember-1.1
  context_length: 200000
  supports_vision: true
```

### 🤔 Reasoning

Max is the top level Muse Ember 1.1 accepts through OpenCode Go, which takes `minimal`, `low`, `medium`, `high`, `xhigh` and `max` and rejects `none`. It gives Lemon the most room to think through Roblox code, long missions and playtest failures. It spends more of the Go allowance and makes replies slower, which the subscription makes affordable.

```yaml
agent:
  reasoning_effort: max
```

### 🗜️ Context compression

Lemon uses a 200,000-token working context window and starts compressing near 85% of its usable input budget. This leaves room for new messages and reduces the old context sent on later calls; output-token reservation can make the trigger lower than 170,000 tokens.

```yaml
compression:
  threshold: 0.85
```

### 🔁 Turn limit

The 500-step cap stops a runaway task from consuming credits indefinitely. The run budget is three hours, because a detailed 3D model takes 30 to 60 minutes of building and looking at renders before its review, and a long task with several rounds of renders needs more. At 144 minutes Hermes tells him to stop discovery and verification and deliver what he has, without cutting the turn off. Three hours leaves about 22 seconds for each step, so the step cap is what limits ordinary work. The budget covers his own turn only: a sub-agent has its own 249 steps and stops after an hour without progress.

```yaml
agent:
  max_turns: 500
  run_budget_seconds: 10800
```

### 🧭 Execution guidance

Hermes adds three prompt blocks for some models, DeepSeek among them, that tell Lemon to keep calling tools until the task is complete and verified, and to treat "done" as every criterion verified. In his sessions they kept him working in silence for 6 to 27 minutes before the group saw anything. They are off, and his soul's Honest results keep their useful rules: no invented results, tools for checkable facts, read-back after external writes and acting in the same turn.

```yaml
agent:
  task_completion_guidance: false
  tool_use_enforcement: false
  execution_guidance: false
```

### 🔒 Conversation search

Hermes' `session_search` can read another profile's conversations, so Lemon disables it across chats and scheduled runs.

```yaml
agent:
  disabled_toolsets: [session_search]
```

### 📝 Instruction files

Keeping a game's `AGENTS.md` current is part of Lemon's feature work, and Hermes' default asks a person to approve every write to it, which stalled him for five minutes and then blocked the edit. The setting also covers `CLAUDE.md`, `.cursorrules`, a project's `.hermes/` files and any project file named `SOUL.md`. His own soul lives in the Hermes container, outside his workspace.

```yaml
security:
  protected_instruction_files: false
```

### 🧠 Built-in memory

Lemon's built-in agent notes and user profile are off while his role takes shape. New sessions omit both memory blocks and the built-in memory tool. The old `MEMORY.md` and `USER.md` are deleted, because Hermes Talk reads those files from disk and ignores this setting. His skills remain enabled.

```yaml
memory:
  memory_enabled: false
  user_profile_enabled: false
```

### 🕒 Timezone

São Paulo time, so anything scheduled for the group fires at the hour Petri means, not in UTC.

```yaml
timezone: America/Sao_Paulo
```

### 💭 Replies

Lemon hides reasoning and shows one short line per tool call, with the tool's name and a 10-character preview of its argument, so the group can follow what he is doing without reading the code and file contents he passes. On Discord those lines are deleted once his reply arrives, so the thread keeps only what people and Lemon said; a failed run keeps them. While they show, the Better Chat plugin puts them in a block quote (`> `), so they read apart from what Lemon says. A footer on final replies shows the model, the last model call's context-window percentage and how long the turn took.

```yaml
display:
  show_reasoning: false
  tool_progress: all
  tool_preview_length: 10
  runtime_footer:
    enabled: true
    fields: [model, context_pct, latency]
  platforms:
    discord:
      cleanup_progress: true
```

### 🎙️ Voice

Lemon transcribes Telegram voice messages with OpenAI Whisper and replies in audio when asked, using OpenAI TTS. The language is fixed to Portuguese so Whisper does not misidentify short clips. The empty `instructions` keep the voice's own tone: Hermes otherwise asks OpenAI for a warm, relaxed delivery. Voice chat in the desktop app and command line stays `chained`, so it goes through his own model instead of a live voice model.

```yaml
stt:
  provider: openai
  language: pt

tts:
  provider: openai
  openai:
    voice: ballad
    instructions: ""

voice:
  voice_chat_mode: chained
```

```bash
VOICE_TOOLS_OPENAI_KEY=…
```

Live conversation in a Discord voice channel is a separate path, handled by the Hermes Talk plugin under Plugins. It keeps this speech-to-text and text-to-speech setup for voice messages and spoken replies in text chats.

### ⏰ Scheduled replies

His scheduled replies arrive as he wrote them, without Hermes adding a cron title, job ID, separator or footer on any platform.

Hermes can also suggest new scheduled jobs on its own. That is off, so he schedules only what someone asks for.

```yaml
cron:
  wrap_response: false
  proactive: false
```

### 📊 Usage report

Lemon posts how much of the OpenCode Go allowance is used, for the 5-hour, weekly and monthly limits, in `#lemon-routines` at 05:00 and 18:00. It is a script-only job, so no model runs and the report costs nothing from those limits. Copy [`go-usage.py`](scripts/go-usage.py) to the `scripts/` folder of his profile and create the job once; `discord` is his home channel.

```bash
hermes -p lemon cron create "0 5,18 * * *" \
  --name "Uso do OpenCode Go" \
  --deliver discord \
  --no-agent --script go-usage.py \
  --timezone America/Sao_Paulo
```

### 📡 Messaging

Lemon's Discord bot accepts messages from a 20-person allowlist, with IDs and token in his private `.env`. Gateway restart notices remain on; his home channel is Pepper's Discord channel, though this Hermes version sends home-channel notices only for the default profile.

On Discord, Hermes' own 👀 and ✅ reactions are off. It marks a message ✅ as soon as a turn ends, and a turn that hands work to sub-agents ends right away, so the group saw "done" ten minutes before the work was. The Better Chat plugin reacts instead, described under Plugins.

His Telegram bot uses the same allowlist principle. Users who may contact him by DM are listed in `TELEGRAM_ALLOWED_USERS`; group-only access is set separately. Reactions give visual feedback while he works.

```yaml
platforms:
  discord:
    enabled: true
    gateway_restart_notification: true
  telegram:
    enabled: true
    reactions: true
```

```yaml
discord:
  reactions: false
```

### 💡 First-time tips

Hermes appends a "first-time tip" to the first message that arrives while Lemon is busy, and to the first long tool run, then records it as seen. This version records it in the default profile's `config.yaml` but checks Lemon's, so he repeated the busy tip on every message sent mid-run. Both tips are marked as seen in his config.

```yaml
onboarding:
  seen:
    busy_input_prompt: true
    tool_progress_prompt: true
```

### 🧰 Tools

Lemon's Discord and Telegram tools cover research, image analysis, tasks, scheduled routines, Roblox assets, paired Roblox Studio instances, terminal and file access, code execution, skill management and text-to-speech replies. `cronjob` lets him create and manage scheduled jobs for the group; it was missing, so he could not even list his routines. Terminal and file tools work in his SSH sandbox. `execute_code` can script repeated web, file and terminal calls, but cannot call Roblox Assets MCP. The `tts` toolset supplies `text_to_speech`, so the voice configured above is a tool he can actually call. `delegation` lets him start sub-agents, which the `modelling` skill uses for its two reviewers. `image_gen` supplies `image_generate`, set up under Image generation.

```yaml
platform_toolsets:
  discord: [web, vision, todo, clarify, cronjob, roblox-assets, studio, terminal, file, code_execution, skills, tts, delegation, image_gen]
  telegram: [web, vision, todo, clarify, cronjob, roblox-assets, studio, terminal, file, code_execution, skills, tts, delegation, image_gen]
```

### 🖼️ Image generation

Lemon generates images through Pollinations with one model, `microsoft/mai-image-2.7-flash`, chosen for its low price per image. Hermes has no Pollinations provider, so the OpenAI image plugin points at Pollinations' OpenAI-compatible endpoint and sends the model name as is. The `image_generate` tool takes no model argument, so he can't pick another one.

Hermes names the saved file after the model, and the slash in `microsoft/...` turns that name into a subfolder, `cache/generated/images/openai_microsoft/`, which Hermes doesn't create. Without it every image fails with "Could not save image to cache", so the folder was created by hand in his profile. Hermes never sweeps `cache/generated`, so it stays.

```yaml
image_gen:
  provider: openai
  openai:
    base_url: https://gen.pollinations.ai/v1
    key_env: POLLINATIONS_API_KEY
    model: microsoft/mai-image-2.7-flash
```

### 🤝 Delegation

A sub-agent runs on Lemon's model with his tools and skills, minus delegation, `clarify`, memory, messaging and cron jobs, and sees only the task he writes for it. Three children at a time is the working limit, set in his SOUL, and leaves room for one more while the two reviewers of the `modelling` skill are running; Hermes' own cap is set to ten, so a swarm skill can ask for more than three. Each child gets 249 steps and is stopped after an hour without progress, so a slow job isn't cut short. Hermes v1 has no step cap for sub-agents, and its upgrade deletes a cap of exactly 250, which is why the number is 249. Hermes' defaults keep children from starting their own, and run them in the background: his turn ends when they start, and their reports come back together as a new message.

A sub-agent inherits his model unless a task asks for a named route. The official [Advanced Delegation](https://github.com/NousResearch/hermes-official-plugins/tree/main/advanced-delegation) plugin adds an optional `option` field to each task of `delegate_task`, and the only option offered is `swarm`: `beam-contributor` (Reflection's Beam) on OpenCode Go, a free text-only model that is weaker than his own but better than none. A task that leaves `option` out, which is every ordinary delegation, runs exactly as before. No `default` is set for that reason. A swarm skill tells him to pass `option: swarm` on every task; the list holds only that name, so he cannot pick any other model, and an invented name is refused before a sub-agent starts. If he forgets the option, the task runs on his own model, which costs more but breaks nothing. Beam is free in exchange for training on prompts and replies, which are kept for 30 days, and OpenCode Go only serves it while the workspace privacy setting **Allow paid endpoints that train on request data** is on. So a swarm task carries no credentials and no personal data; project files and code are fine to send, because nothing Lemon builds is critical.

```yaml
delegation:
  max_iterations: 249
  max_concurrent_children: 10
  child_timeout_seconds: 3600
  backend: model_map
  backends:
    model_map:
      options:
        - name: swarm
          description: A free model for swarm work only. Use it solely when a swarm skill says so; otherwise leave the option out.
          provider: opencode-go
          model: beam-contributor
```

The `delegation.backend: model_map` mode makes `delegation.model` and `delegation.provider` inactive, which is harmless here because neither is set. Hermes' cap is one number for every delegation, and it has no limit per route or per skill, so the three-at-a-time rule for ordinary work lives in his SOUL and is a rule he follows, not one Hermes enforces: his SOUL also has him politely decline a request for more than three standard sub-agents. If he ignores it, an ordinary task can start up to ten paid sub-agents.

### 📚 Skills

Lemon keeps skills for game development, research, creative work, media and documents, including his local GitHub App and code execution workflows. The shared skills below live in this repository and apply across projects.

| Skill | Purpose | Status |
|---|---|---|
| [`assets-search`](skills/assets-search/SKILL.md) | Find and evaluate Roblox Creator Store assets. | Confirmed |
| [`assets-answering`](skills/assets-answering/SKILL.md) | Present labeled asset previews in Discord. | Confirmed |
| [`onboarding`](skills/onboarding/SKILL.md) | Introduce Lemon and help collaborators connect Studio. | Confirmed |
| [`controls`](skills/controls/SKILL.md) | Explain skill shortcuts and session commands. | — |
| [`feedback`](skills/feedback/SKILL.md) | Record feedback about Lemon as a public issue for triage, with the session ID so Petri can find the Langfuse traces. | — |
| [`session-id`](skills/session-id/SKILL.md) | Give the current session's ID, which `feedback` loads. | — |
| [`design`](skills/design/SKILL.md) | Explore gameplay and creative decisions with the group. | — |
| [`planning`](skills/planning/SKILL.md) | Prepare a group plan and a technical handoff. | — |
| [`create`](skills/create/SKILL.md) | Scaffold a new, empty game as a local Git repository. | — |
| [`mission`](skills/mission/SKILL.md) | Run one long, full-effort job: preflight, a required question round, a mission plan in `mission.md` attacked by two rounds of three reviewers before he sends it, routed sub-agents and an end-to-end playtest. | — |
| [`swarm`](skills/swarm/SKILL.md) | Split a big job into independent pieces for up to ten helpers on the free swarm model, then integrate and check every result. Only a person starts it. | — |
| [`architecture`](skills/architecture/SKILL.md) | Decide who owns what and how features connect, when planning and before building. | — |
| [`architecture-rojo`](skills/architecture-rojo/SKILL.md) | Where files go in a Rojo project, with a tested worked example and the architecture checks. | — |
| [`architecture-netcode`](skills/architecture-netcode/SKILL.md) | Split work between server and client: intent, validation, replicated state and prediction. | — |
| [`install`](skills/install/SKILL.md) | Set up a game's toolchain in a worktree. | Confirmed |
| [`modelling`](skills/modelling/SKILL.md) | Build a custom 3D model in Blender from a written spec, with two sub-agent reviewers before delivery. | — |
| [`rendering-in-modal`](skills/rendering-in-modal/SKILL.md) | Render previews and final images on a short-lived Modal GPU, with timings. | — |
| [`refsheet`](skills/refsheet/SKILL.md) | Generate a reference sheet of an object in one fixed presentation, and measure it into a proportion sheet. | Confirmed |
| [`texture`](skills/texture/SKILL.md) | Find and choose textures and materials. | — |
| [`texture-answering`](skills/texture-answering/SKILL.md) | Present texture previews and material choices. | — |
| [`texture-search-in-ambientcg`](skills/texture-search-in-ambientcg/SKILL.md) | Find ambientCG texture maps. | — |
| [`texture-search-in-polyhaven`](skills/texture-search-in-polyhaven/SKILL.md) | Find Poly Haven texture maps. | — |
| [`serve`](skills/serve/SKILL.md) | Manage a game's Studio preview, keeping one address for the whole thread. | — |
| [`test`](skills/test/SKILL.md) | Check changes and coordinate Studio playtesting. | — |
| [`playtest`](skills/playtest/SKILL.md) | Play the game in a Studio paired with Lemon Pairing: connection states, routine and what counts as verified. | — |
| [`devex`](skills/devex/SKILL.md) | Build and audit a game's Studio-only dev controls, each owned by the feature it changes. | — |
| [`studio`](skills/studio/SKILL.md) | Paired Studio tools: what each one does, DataModel rules and an error cookbook. | — |
| [`document`](skills/document/SKILL.md) | Record game decisions and contributor guidance. | — |
| [`deliver`](skills/deliver/SKILL.md) | Deliver a change through checks and a merge, by pull request or locally. | — |

Run [`sync-skills.sh`](sync-skills.sh) with Lemon's existing profile skills directory as its argument when applying this configuration; it requires `rsync` and write access to that directory. It replaces every skill directory in `skills/` in full, since the folder holds only repository-managed skills, including files Lemon changed or added inside them. His other skills remain managed by Hermes. The sandbox image supplies the asset-labeling helper used by `assets-answering`.

Lemon recommends `$` shortcuts for his workflow skills (`$planning`, `$create`, `$modelling`, `$feedback`) and loads the matching skill through `skill_view`, reserving `/` for Hermes and plugin commands (`/pair`, `/stop`, `/new`). `planning` and `modelling` also avoid Hermes' built-in `/plan` and `/model` commands, so they stay reachable through Hermes' `/skill` autocomplete as well.

The listed disabled skills are hidden from his prompt but remain installed; `advanced-delegation:model-routing` is the plugin's own skill, which tells an agent to send each sub-agent task to the cheapest model that passes and would have him use the free swarm route for ordinary work; new skills are enabled unless explicitly disabled. The setup, preview and test skills describe the toolchain every game shares. `create` carries a bare game template, with Rojo, Wally, StyLua, Selene, Jest, the Studio test scripts and `sleitnick/signal` but no README, license or CI; Hermes copies it into his sandbox with the skill. The template builds games as `<family>/<feature>` folders inside `src/server`, `src/client` and `src/shared` and ships `make check-architecture`, a Python checker whose rules live in `architecture.toml`, so a require that points at nothing or a feature reaching into another fails before Studio does.

Every skill description fits the 60 characters Hermes shows in its skill index and begins with its trigger. Longer descriptions are clipped there, which hides the part Lemon routes on; the repository-managed skills bypass Hermes' own check when `sync-skills.sh` copies them, so the limit is kept by hand.

```yaml
skills:
  disabled:
    - advanced-delegation:model-routing
    - airtable
    - arxiv
    - baoyu-infographic
    - box
    - claude-code
    - claude-design
    - codex
    - computer-use
    - design-md
    - document-to-action-items
    - dogfood
    - email-inbox-triage
    - google-workspace
    - himalaya
    - inspecting-hermes-desktop-dom
    - llm-wiki
    - manim-video
    - meeting-action-items
    - node-inspect-debugger
    - notion
    - obsidian
    - opencode
    - popular-web-designs
    - product-price-monitor
    - python-debugpy
    - requesting-code-review
    - songsee
    - teams-meeting-pipeline
    - test-driven-development
    - weekly-review-planning
    - xurl
```

### 🪞 Background review

Hermes' background review is off. After his turns it asked him to update his skills with "Be ACTIVE" pressure: it added 7 to 21% more tool calls to long sessions, grew his skill list from 28 to 53 in four days, and Hermes refused 42% of its writes. New skills come from this repository or a deliberate `/refine`.

```yaml
auxiliary:
  background_review:
    enabled: false
```

### 🖥️ Workspace

Lemon's terminal and file tools use a persistent lab container over SSH, isolated from the shared Hermes container. Games are checked out under `/home/lemon/workspace/projects`, and only his SSH key grants access. A game made with `create` is a local Git repository without a remote until Petri creates its GitHub repository. roblox-with-swe stays checked out as a reference, but his soul retires it from further work. The image carries Blender 5.3.1, the official build, `ripgrep`, `jq`, `file`, `xxd`, `ss`, SciPy, Rokit, Lune, `cloudflared` and `zrok2`. Lune lets him open `.rbxm` and `.rbxl` files without a paired Studio; the project pins its Roblox tools separately. Blender scripts can use `bpy` through Blender's bundled Python in background mode. Modeling and export run locally; every render, previews included, goes to Modal because the lab has no GPU.

The workspace can run the game's automated tests through OCALE, alongside formatting, linting and build checks. FFmpeg and ffprobe inspect and convert media for audio previews.

The sandbox includes the Modal client. The lab supplies `MODAL_TOKEN_ID` and `MODAL_TOKEN_SECRET` to its entrypoint, which requires both and makes them available to SSH sessions. The `rendering-in-modal` skill sends packed Blender scenes to a separate `lemon-render` image on Modal, which has the same Blender version so it opens what he saves; the image runs a single-use T4 function with no warm pool, and each job reports how long the cold start and each render took. FBX export remains local.

```yaml
terminal:
  backend: ssh
  ssh_host: lemon-sandbox
  ssh_user: lemon
  ssh_key: /opt/data/profiles/lemon/ssh/lemon_sandbox_ed25519
  cwd: /home/lemon/workspace
  credential_files:
    - github-app.pem
```

### 🐙 GitHub App

Lemon uses a GitHub App installed on the game repository and Pepper. Its short-lived tokens let him create branches and pull requests under his bot identity; feedback issues go to Pepper with a token restricted to that repository and issue writes. The private key is mounted read-only from the lab and copied into his sandbox for Git operations. He opens pull requests against a game's base branch and merges them once someone in the thread says the change is finished and the required checks pass. Local games without a GitHub repository are merged into their local `main` instead.

```text
App ID         5568797
Installation   177566137
Key            secrets/lemon-github-app.pem → /opt/data/profiles/lemon/github-app.pem (read-only)
```

The `github-app-auth` skill holds these identifiers and mints the tokens. Hermes manages the skill outside this repository.

### 🔌 MCP servers

Roblox Assets MCP lets Lemon search Creator Store listings, inspect asset metadata, request temporary download links, and upload and manage owned assets. Hermes starts the server over SSH in Lemon's sandbox, so it can read files from his workspace. Its Open Cloud key and configured upload owner are supplied to the sandbox by the lab, not by Hermes. Uploading an asset does not create a public Creator Store listing.

Lemon Pairing (`studio`) connects Lemon to remote Roblox Studio instances on collaborators' computers over the lab's private `lemon-pairing` relay, so he can run allowlisted playtesting and inspection tools without opening ports on anyone's machine. Hermes reaches `/mcp` over the `lab` Docker network with `LEMON_PAIRING_RELAY_TOKEN`, and the `lemon-pairing` plugin stamps each call with the chat or thread so it only reaches the Studios paired to it.

| Server | What it gives the agent | Link |
|---|---|---|
| `roblox-assets` | Creator Store search, delivery and owned asset lifecycle management | [Roblox Assets MCP](https://github.com/Petri-Hub/roblox-assets-mcp) |
| `studio` | Allowlisted Roblox Studio MCP tools from remote Studios paired to the thread | [Lemon Pairing](https://github.com/Petri-Hub/lemon-pairing) |

```yaml
mcp_servers:
  roblox-assets:
    command: ssh
    args:
      - -T
      - -o
      - BatchMode=yes
      - -o
      - StrictHostKeyChecking=yes
      - -o
      - UserKnownHostsFile=/opt/data/profiles/lemon/ssh/known_hosts
      - -i
      - /opt/data/profiles/lemon/ssh/lemon_sandbox_ed25519
      - lemon@lemon-sandbox
      - /opt/roblox-assets-mcp/bin/roblox-assets-mcp
  studio:
    url: http://lemon-pairing:8080/mcp
    headers:
      Authorization: "Bearer ${LEMON_PAIRING_RELAY_TOKEN}"
```

Use the actual private-key path configured for Lemon's terminal if it differs. Before enabling this configuration, add the sandbox's verified persistent SSH host public key to the specified `known_hosts` file under the hostname `lemon-sandbox`; the lab's sandbox README describes the key's location. Keep any existing entries. SSH must be able to authenticate non-interactively, and the host key must match after container replacement. SSH carries MCP protocol messages over standard input and output; do not add a terminal (`-T`) or commands that print banners to standard output.

### 🗂️ Session retention

Ended conversations are kept instead of being automatically pruned after 90 days.

```yaml
sessions:
  auto_prune: false
```

### 🧱 Plugins

Langfuse records Lemon's turns, model calls and tool use in the shared Hermes project under the `lemon` environment, so the agents can be filtered apart. The lab enables full capture, including prompts, replies and tool payloads.

Lemon Pairing registers the `/pair` command and a `post_gateway_admission` hook for `$pair` — both asking the lab relay for a single-use pairing code and replying with the companion's loopback URL — plus a `pre_tool_call` hook that overwrites `_bridge` on every `mcp__studio__*` call from Hermes' session context so the model cannot route calls to another thread's Studio. It is installed directly from the repository subdirectory (`hermes -p lemon plugins install Petri-Hub/lemon-pairing/apps/plugin --enable --yes-deps`) and updated non-interactively with `--force` added to the same command.

Better Chat puts one reaction on the first message of each thread, the one the channel shows, so a glance down the channel tells which threads he is busy in: ⏳ while he works, ✅ once the answer is in the thread, ❌ if he could not finish and ❓ while he waits for an answer, either to a `clarify` question or because his reply ends with a question. When he hands work to sub-agents it posts a list under his reply, in small text, headed by "3 agentes trabalhando" with each agent numbered, ticks each one off as it finishes and keeps the lines, with the total time in the header, when all are done. ✅ waits until he has written up what the sub-agents found. The list shows the first line of each sub-agent's task, which his SOUL tells him to write as a short title. It is installed from a pinned commit (`hermes -p lemon plugins install Petri-Hub/hermes-better-chat --ref <commit> --enable --yes-deps`) and updated by running the same command with `--force` and a new commit. It needs sub-agents to run in the background, which is Hermes' default on Discord, and it uses Hermes' private Discord reaction methods, so check a message after each Hermes upgrade.

Better Chat also tidies his replies. After a turn with at least 10 tool calls or 60 seconds, the comments he wrote between tools, his reasoning and the turn's statistics go into collapsed sections of the final reply, where the group can open them without them filling the thread. The footer gets icons and a readable model name.

Advanced Delegation is the official plugin from Nous Research, installed from a pinned commit of `hermes-official-plugins` (`hermes -p lemon plugins install advanced-delegation --ref <commit> --enable --yes-deps`) after reading its code: its Python makes no network or model calls and writes no files, and only the scripts of its bundled skill, which is disabled, start processes. Its routes live under Delegation. A chat keeps the delegation mode it started with, so a change applies from `/new`.

Hermes Talk is the community plugin that lets Lemon hold a live conversation in a Discord voice channel with OpenAI Realtime, instead of the chained speech-to-text, model and text-to-speech path that voice messages use. Realtime listens and answers as speech in one model, so replies start sooner and people can interrupt him. It is installed from a pinned commit (`hermes -p lemon plugins install TheSmokeDev/hermes-talk --ref <commit> --enable --yes-deps`), without the optional terminal-audio extra, after skimming the code: the network calls go to OpenAI, and the other providers it knows (xAI, Google, ElevenLabs, a phone service) stay unused unless their keys are set. The pinned commit is the author's own fix for finished work that was never announced in the call ([PR #284](https://github.com/TheSmokeDev/hermes-talk/pull/284)); it moves to the next release that includes it. A call starts with `/talk join` and ends with `/talk leave`. `discord_auto_join` is on, so `/talk join` also makes the bot join the voice channel the operator is in, and `/voice join` first is not needed.

The voice channel is shared by the group, so the plugin's operator list matters. Anyone in the channel can talk to Lemon and ask questions, but only the Discord users listed in `TALK_DISCORD_OPERATOR_USER_IDS` can make him run tools that change something, and the plugin tells speakers apart by the audio stream, not by the model's guess. The list holds Petri and one teammate, and the real IDs live only in the live profile. Hermes reads it again for each call, so a change applies from the next `/talk join`, without a restart. One malformed ID empties the whole list, so nobody would be an operator. The microphone is open with server-side turn detection and there is no wake word, so everyone in the channel is heard.

Talk uses its own key variable, `TALK_OPENAI_API_KEY`, which holds the same OpenAI key Lemon already uses for voice messages. It also calls the gateway's API server to have Lemon work during the call. The lab runs one gateway for all profiles, which answers for each under `/p/<profile>/`, so `TALK_API_SERVER_URL` points at `/p/lemon`. Without it the work runs as the default profile, Pepper, in her sandbox and with her memory. A profile's address only accepts that profile's own `API_SERVER_KEY`, so Lemon has one and `TALK_API_SERVER_KEY` carries the same value. Realtime is billed by audio tokens, so a call costs more than a voice message, and the key's spending limit in the OpenAI project is the ceiling. The model is `gpt-realtime-2.1-mini`, about a third of the full model's audio price ($10 against $32 per million input tokens, and $20 against $64 output), because the call only needs to talk and hand work to Lemon himself; switch `TALK_MODEL` to `gpt-realtime-2.1` if the mini's replies feel too thin. The voice is `ballad`, the one Lemon already has for text-to-speech, so he sounds the same in both. Realtime offers ten voices (`alloy`, `ash`, `ballad`, `coral`, `echo`, `sage`, `shimmer`, `verse`, `marin`, `cedar`) and all of them also exist in OpenAI TTS, which has a few more. The language is set to Portuguese so the call does not guess it from short phrases.

Discord voice also needs the system `libopus` library, which the Hermes image includes since v1.

| Plugin | What it gives the agent | Link |
|---|---|---|
| `langfuse` | Traces, sessions, usage and cost in the shared Hermes project | [Official Langfuse plugin](https://github.com/NousResearch/hermes-official-plugins/tree/main/langfuse) |
| `lemon-pairing` | `/pair` and `$pair` handlers for one-time codes and `_bridge` thread stamping on Studio calls | [Lemon Pairing plugin](https://github.com/Petri-Hub/lemon-pairing/tree/main/apps/plugin) |
| `better-chat` | A status reaction, a live sub-agent list, quoted tool lines, collapsed sections and a cleaner footer, on Discord | [Better Chat](https://github.com/Petri-Hub/hermes-better-chat) |
| `advanced-delegation` | An optional per-task model route for sub-agents; only `swarm` is offered | [Advanced Delegation](https://github.com/NousResearch/hermes-official-plugins/tree/main/advanced-delegation) |
| `hermes-talk` | Live voice conversation in Discord voice channels with OpenAI Realtime and an operator list for tools that change things | [Hermes Talk](https://github.com/TheSmokeDev/hermes-talk) |

Plugins stay at the version installed by hand. Hermes updates them every day on its own otherwise, and an update could change an agent overnight. The second setting names the plugins Hermes now adds to every profile as already offered, so it doesn't install them.

```yaml
plugins:
  auto_apply: false
  enabled:
    - langfuse
    - lemon-pairing
    - better-chat
    - advanced-delegation
    - hermes-talk
  entries:
    better-chat:
      settings:
        language: pt-BR
        quote_tool_progress: true
        fold_interim_messages: true
        show_thinking: true
        show_turn_stats: true
        pretty_footer: true
        details_min_tool_calls: 10
        details_min_seconds: 60
    hermes-talk:
      settings:
        voice_language: Portuguese
        discord_auto_join: true

_default_plugins_installed: [google, hermes-mobile-app-connector, qqbot, weixin]
```

```bash
HERMES_LANGFUSE_PUBLIC_KEY=…
HERMES_LANGFUSE_SECRET_KEY=…
HERMES_LANGFUSE_BASE_URL=https://us.cloud.langfuse.com
HERMES_LANGFUSE_ENV=lemon
```

```bash
LEMON_PAIRING_RELAY_URL=http://lemon-pairing:8080
LEMON_PAIRING_RELAY_TOKEN=…
```

```bash
API_SERVER_KEY=…
```

```bash
TALK_OPENAI_API_KEY=…
TALK_API_SERVER_KEY=…
TALK_API_SERVER_URL=http://127.0.0.1:8642/p/lemon
TALK_DISCORD_OPERATOR_USER_IDS=…
TALK_VOICE=ballad
TALK_MODEL=gpt-realtime-2.1-mini
```

### ⏱️ Wakapi

The lab's `wakapi-lemon` reporter sends Lemon's activity to his own Wakapi user every five minutes, separate from Pepper's and Mint's stats.

## References

- [Environment variables](.env.example): every variable Lemon needs, with placeholders instead of real values
- [Changelog](CHANGELOG.md): every change made to him, in the words it was asked for
- [Soul](SOUL.md): who he is, how he talks and the rules he follows
- [Lemon sandbox](https://github.com/Petri-Hub/lab/tree/main/sandboxes/lemon-sandbox): the container his commands run in, in the lab
