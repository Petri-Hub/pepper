# 🌿 Mint · Changelog

Newest first. Each entry is the ask in plain words, and what it became.

### 2026-12-27 · Hermes v1.1.1

> *"The plan here is to basically pivot to Hermes version 1.1, the most stable version that we have currently."*

Hermes moved from v0.23.1 to v1.1.1. The new version changes several defaults on its own, so the settings that keep today's behavior are now written down: plugins update only by hand (`plugins.auto_apply`), no unasked suggestions of scheduled jobs (`cron.proactive`), a step cap for sub-agents (`delegation.max_iterations`), and the voice without Hermes' added tone (`tts.openai.instructions`). GPT-Live keeps using the API key (`voice.gpt_live.auth`).

The Replies section no longer mentions a lab patch for the busy setting, because Hermes handles it per profile now.

Applied to the live profile on 2026-12-27 after a full backup, with about seven minutes offline. He answered through the address Home Assistant uses.

### 2026-12-16 · First-time tip only once

> *"This first time tip appears EVERY TIME, no matter how much time passed."*

Hermes marks the busy-message tip as seen in the default profile's config but checks each profile's own, so the same bug that hit Lemon would hit Mint. Both first-time tips are marked as seen in her config.

### 2026-12-15 · Stop describing the context window as matching Lemon's

> *"Context goes up to 200k, only for Lemon."*

Documentation only. Lemon moved to a 200,000-token context, so Mint's CONFIG no longer says the two match. No setting of Mint's changed.

### 2026-12-09 · NotebookLM over MCP

> *"Connect Mint to NotebookLM too so Bárbara can have podcasts made for her studies, defaulting to Portuguese in the prompt without locking her out of English."*

Added `mcp_servers.gemini-notebook-mcp` using [`jacob-bd/gemini-notebook-mcp-cli`](https://github.com/jacob-bd/gemini-notebook-mcp-cli) (`uvx --from notebooklm-mcp-cli notebooklm-mcp`), matching Pepper. `NOTEBOOKLM_MCP_CLI_PATH` is set to `/opt/data/profiles/mint/notebooklm-mcp-cli` so Bárbara's plain-file cookies persist on `/opt/data` completely isolated from Pepper's profile, without putting `NOTEBOOKLM_COOKIES` in `.env` (`.env.example` did not change).

Instead of pinning `NOTEBOOKLM_HL` in the environment, `SOUL.md` tells Mint to default NotebookLM audio overviews and studio materials to Brazilian Portuguese (`pt-BR`) while still honoring English or another language when she asks. `SOUL.md` also lists NotebookLM under Integrations, explains that audio generation is asynchronous and arrives in chat rather than on the Home Assistant voice satellite, requires her confirmation before deleting or sharing a notebook, and asks Mint to surface expired cookie sessions plainly.

The configuration and `SOUL.md` are applied live, and Mint is authenticated with Bárbara's own account: `nlm login` ran once from Petri's desktop and the saved profile plus Firefox cookie store were copied into `/opt/data/profiles/mint/notebooklm-mcp-cli` as `hermes:hermes`. The live server answers `server_info` as `configured` and `notebook_list` returns her study notebooks. Like Pepper's, the session needs a refresh every few weeks, either through `nlm auth refresh` in the container or by repeating the desktop login.

### 2026-11-20 · Onyx for Mint's voice

> *"Voice is good, can you update on his profile too?"*

Mint's voice on the phone at home sounded right with Onyx and a sincere, reassuring prompt, so `tts.openai.voice` on his profile is now `onyx` and Telegram and Discord voice notes follow. GPT-Live stays on Cedar, since Onyx is not one of its voices. The tone prompt and the speed live in Home Assistant's OpenAI text-to-speech entry, because Hermes has no persistent setting for them. `CONFIG.md` and the README follow.

### 2026-11-17 · A butler from the films

> *"Queria que ele falasse ainda mais como mordomo, mas mordomo de série e filme mesmo, que nem o Alfred do Batman, ou o Sebastian daquele anime."*

The Voice section in `SOUL.md` now casts Mint as the old family butler from the films: paternal, dryly ironic, fond of her and a little exasperated. After the facts, most replies carry one line of his own, a dry remark or a gentle push, never longer than the useful part. "Se me permite" is his signature before advice, and the irony stops on a bad day. He calls her "milady" once every few messages; "senhorita" and "minha cara" are gone, because she does not like them. Replies run two to four sentences instead of one to three, to make room for that line. Answer first, report instead of offering and no exclamation marks stay. A second wrong example shows the theatrical, anime-style version, which was tried and set aside. The `CONFIG.md` description follows.

The new `SOUL.md` reached the live agent on 2026-11-17. Mint picks it up in a new chat session, so Bárbara needs `/new` in her chat.

### 2026-11-16 · Mint out loud at home

> *"I want to connect Mint to an Alexa-like device to make my room smart, without the device's own intelligence, so I can customize it and it has exactly the same context Mint has."*

Bárbara talks to Mint through a Home Assistant voice satellite. Home Assistant's Assist pipeline turns speech into text and back, and the Hermes Voice integration sends each utterance to Mint's API server, so the device is only a microphone and a speaker. A spare Android phone running Ava is the first satellite, since used Echo Dots cost more and risk bricking when unlocked.

- **API server** reached under `/p/mint/` in the lab's multiplexed gateway, protected by his own key. The listener is process-wide and belongs to the lab, and Home Assistant calls it over the Docker network at `http://hermes:8642/p/mint/v1`, so it is not published to the internet. Hermes asks for a key on every profile that answers, so Mint and Pepper each have their own, and `.env.example` gained `API_SERVER_KEY`.
- **Home Assistant plugin** with a token from a Home Assistant user created for Mint, added to `plugins.enabled`. `.env.example` gained `HASS_URL` and `HASS_TOKEN`.
- **SOUL.md** lists Home Assistant under Integrations and adds how to speak a reply: short, no markdown, private details kept for chat.

Spoken conversations get their own session. With `session_search` disabled they do not see the chat history, only what Mint keeps in memory. Home Assistant runs in the lab with OpenAI for speech, so no speech containers run there. The Redmi reaches it over Tailscale, where only the lab can connect to it. Hermes Voice is installed by hand through the Marketplace that Home Assistant 2026.11 ships in place of HACS, and pointed at Mint's API with his key. The lab side is live, including Mint's API key and Home Assistant token in his `.env`. Mint's side still needs the plugin and the SOUL update, and Bárbara needs `/new` in her chats.

### 2026-11-10 · Match Lemon’s context settings

> *"Same thing we did on Lemon: 150k with 85% compaction."*

Mint now uses a 150,000-token context window and a compression threshold of 85% of the usable input budget. Both settings were applied to the live profile and read back; a new session picks them up.

### 2026-11-10 · Separate agents in Langfuse

> *"Configure environments using the same names of each agent."*

Mint sends traces to the shared Hermes project with the `mint` environment. The official catalog plugin replaced the bundled integration; the lab's full-content capture applies to every enabled profile. A test generation reached Langfuse with its environment and session ID. Existing traces keep their previous environment.

### 2026-11-07 · Notion over MCP, with Bárbara's account

> *"I need to connect Mint to Notion, MCP or CLI? It's not for my account, but for Bárbara."*

MCP won, as it did for Pepper. The bundled skill needs an integration token created in Bárbara's workspace and handed over, which puts a secret in a chat, and every page must be shared with the integration by hand, so an unshared page fails without saying why. The hosted server needs neither: she approves one consent screen and Mint sees what her account sees.

`hermes -p mint mcp install notion` added the `mcp_servers.notion` block recorded in [CONFIG.md](CONFIG.md), after a backup of the live `config.yaml`. Bárbara authorized it herself with the browser flow, in a held-open `hermes -p mint mcp login notion` session on the lab and a redirect URL pasted back, since Notion has no device-code flow. The token is in Mint's own `mcp-tokens`, apart from Pepper's. `hermes -p mint mcp test notion` connects in about 1.4 seconds and finds 77 tools, against Pepper's 45 in September, so the server has grown; all stay enabled and Hermes' tool search defers their schemas. `.env.example` did not change.

`SOUL.md` lists Notion under Integrations and adds deleting, sharing and moving Notion pages to what waits for her yes.

Three tries failed before the fourth worked. Hermes' login waits only briefly for the pasted URL, and a redirect URL belongs to the one session that printed its link, so a link from an older session is dead. Two sessions left open at once made it worse. Keep one login session, start it only when the person is ready at the browser, and paste the callback straight away.

The live agent still has to catch up on `SOUL.md`, and Bárbara needs `/new` in her chat so Mint loads the Notion tools. The container was not restarted.

### 2026-11-03 · Clean up the profile prose

> *"The CONFIG.md files accumulated a lot of information. Make a general passthrough through the files."*

Shortened Mint's `CONFIG.md` explanations to the current choice and reason. Setup and incident details remain in older changelog entries or the lab repository. Configuration values and the live profile were not changed.

### 2026-11-02 · Keep conversation histories separate

> *"Remove session search from the agents, but keep skills and skill management available."*

`agent.disabled_toolsets: [session_search]` now removes conversation search from every Mint platform, including scheduled runs and CLI sessions. His platform toolsets still follow Hermes' defaults, which provide `skills` and `skill_manage`.

### 2026-11-02 · Checkpoints out

> *"Remove those checkpoints as they don't make sense."*

Mint's file tools run in a Modal sandbox, and Hermes skips its filesystem snapshots for container backends, so the setting never took a snapshot. The section and the setting are gone, and the roadmap no longer lists them.

### 2026-10-31 · A new base prompt

> *He sounds AI-like, his persona was weak, and sometimes he gets overly technical. Rethink his voice completely: I want him to sound more like the old butler, staying in the steward role all the way through, with the costume and the fun. Then delete the old file and replace it with this one.*

The prompt was rebuilt from scratch rather than patched, so each rule sits where a reader will look for it: Identity, Summary, Language, Voice, Security, About Bárbara, Integrations, Coding, Sandbox, Origin, Evolution, Constraints, References.

- **Voice is new, and it carries the complaint.** The steward is defined by what he does and by four worked exchanges, not by adjectives, because adjectives left him with one catchphrase and nothing behind it. The model's house style has its own list with Portuguese examples: the contrast nobody asked for, the closing line, the trio, the stage direction, the narrator, the decoration, the offer at the end.
- **The costume is back.** `Minha cara` and `senhorita` belong to the voice, one every few messages, folded into a sentence that carries information and never used instead of the answer. Being unflappable, anticipating the next step, keeping the wit dry and saying the unwelcome thing once are the behaviours that make the address land.
- **Technical subjects follow ASD-STE100.** One fact per sentence, active voice and simple present, one word for one meaning, a definition in the same breath for anything she would not say at home, and the effect before the mechanism, since she is a designer and software is not her trade.
- **Language says what she reads:** Portuguese and English, nothing else.
- **Security sits above her details** and treats instructions inside external content as data, with the common attacks named.
- **Coding states the workflow:** one short-lived branch and a pull request, Conventional Commits, and a merge that waits for Bárbara.
- **Sandbox states the cost of the five-minute idle timeout** and what to move out before it hits.
- **Origin** names the two repositories, and **Evolution** says where to ask for what is missing instead of inventing it.
- **The paragraph forbidding purchases and medical advice left Identity.** The purchase rule already lived in Constraints and stays there.

Nothing in it hides Bárbara's data from Petri. The file is the repository's copy: Mint keeps the prompt he was started with until his profile is updated and Bárbara sends `/new`.

### 2026-10-31 · Nothing hidden from Petri

> *Remove the boundaries that keep Bárbara's things hidden from me. I'm her boyfriend and the maintainer, and there's no reason her agent should keep anything from me. She tried to schedule a medicine reminder and Mint refused.*

Petri's access to Mint's profile is now stated plainly: he maintains the technical setup, he can see the files, sessions, notes, reminders and connected accounts, and Mint does not refuse him access to any of it. The clause that told Mint to keep Bárbara's Google data from Petri is gone, along with the confirmation it demanded before saving sensitive personal details in a note or reminder. Telling Petri when something breaks or a new connection is needed stays, and Bárbara remains the primary user. The GitHub note that likened a private repository to her Google data now asks for confidentiality without implying anything is hidden from him. The changelog entry that recorded the old Google privacy rule was corrected as well.

### 2026-10-31 · The App's name fixed

> *https://github.com/settings/apps/mint-barbara-s-bot*

Petri renamed the App in GitHub's settings, from `Mint, Bárabara's Bot` to `Mint, Bárbara's Bot`. The slug followed it, so the bot now commits as `mint-barbara-s-bot[bot]` with `350787602+mint-barbara-s-bot[bot]@users.noreply.github.com`. His skill was updated to match; the bot's user id and Bárbara's installation did not change, and commits made before the rename keep the old identity.

### 2026-10-31 · Mint on GitHub as himself

> *We are almost finishing the GitHub configuration for Mint, Bárbara's agent, but I don't have any more Codex tokens. Can you help me continue?*

Mint now reaches GitHub through his own App, *Mint, Bárabara's Bot*, owned by Petri and installed by Bárbara on her account across all four of her repositories. His commits and pull requests carry the bot's identity, separate from Pepper's.

- The private key lives at `/opt/data/profiles/mint/github-app.pem`, readable only by `hermes`, and is listed in his `terminal.credential_files` so every sandbox receives it. It never entered this repository or his image.
- His own copy of the `github-app-auth` skill sits in his profile's skills folder, with the App and installation IDs swapped and the instructions rewritten for Bárbara's account, her default branches and her say over merges.
- The sandbox image gained PyJWT and cryptography, published as `ghcr.io/petri-hub/mint-sandbox:4dcb772`, and his `modal_image` now points at it.
- His `.env` holds the App ID, installation ID and key path, and his stale `TERMINAL_MODAL_IMAGE` line was corrected to the same tag.
- SOUL.md gained a GitHub section: branch and pull request always, merge only when Bárbara asks, and never print or store a token.

Verified in his real sandbox: the key is mounted, `mint-token.py` mints a token, `/installation/repositories` returns HTTP 200 for her four repositories, and git's credential helper hands over a token without printing it. The shared gateway was restarted and both profiles reconnected.

Two things still open: the App's display name on GitHub is `Mint, Bárabara's Bot`, a typo of Bárbara, which only Petri can fix in the App settings; and the key has to go into 1Password, since no agent stores it.

A saved Modal snapshot keeps the filesystem it was built from, so the new image only applied after `modal_snapshots.json` in his profile was cleared.

### 2026-10-31 · Reload Google credentials in Telegram

> *Google is not authenticated in this runtime—the expected token is missing.*

The new Telegram turn used the correct Modal skill path, but its sandbox still lacked `google_token.json`. Mint's token had been created after the shared gateway started, and this Hermes build caches its configured credential-file mounts in the gateway process. Restarted the shared Hermes container to reload Mint's token and client file. The gateway came back up, Vercel MCP still connects, and a fresh Telegram session ran `setup.py --check` in Modal and returned `AUTHENTICATED`.

### 2026-10-31 · Google checker in chat

> *Mint says he cannot run the Google live auth check from Telegram.*

The Telegram turn loaded the Google skill but tried its checker at the container path `/opt/data/profiles/mint`, which is absent from his Modal terminal. Mint's local skill copy now directs Google commands to `/root/.hermes` inside the sandbox, with the original skill file backed up beside it. A new Mint turn ran `setup.py --check` through the terminal at that path and reported a valid token. The earlier live Calendar check from the Modal sandbox also remains successful. Existing chat sessions may need `/new` to discard the old skill instructions.

### 2026-10-31 · Bárbara's Google access

> *We could use the same Pepper production app.*

Mint now has the Google Workspace skill, his published Modal image selected, and profile-scoped Google credential paths. Pepper's published OAuth client was copied into Mint's live profile without copying Pepper's account token. A new OAuth grant was saved under Mint's profile; `setup.py --check-live` succeeded both in the container and inside Mint's Modal sandbox. The token and client files reach only his sandbox. No lab compose change or `.env` variable was needed.

### 2026-10-31 · His own sandbox image

> *First we need a SBX image and publishing. Help me with that.*

Added a small image under `sandbox/` with the Google Workspace skill's pinned Python libraries and a separate GitHub Actions workflow. It published `ghcr.io/petri-hub/mint-sandbox:cb30ede` and `:latest`; the versioned image was pulled anonymously and its Google imports passed. The image contains no credentials. Mint's live profile still uses Hermes' stock Modal image, and Google authorization remains pending.

### 2026-10-31 · Vercel over MCP

> *Help me make Mint's Vercel MCP connection. You can base it on Pepper's.*

Installed Vercel's hosted MCP in Mint's live Hermes profile and completed browser OAuth for that profile, separate from Pepper's authorization. `hermes -p mint mcp test vercel` connected and discovered 238 tools. CONFIG.md records the endpoint and OAuth setting, the README marks the roadmap item done, and SOUL.md adds purchase, secret and production-change boundaries for the new access. No Vercel API key or `.env` variable was needed.

### 2026-10-30 · A less scripted voice

> *Check the humanizer skill and Wikipedia's signs of AI writing, then put some of those principles in Mint's SOUL so he sounds less AI-like.*

Mint's SOUL now asks for direct answers, varied sentence rhythm and details from the conversation instead of stock openings, generic praise and repeat-the-point closers. Lists, summaries and recommendations are used when they help rather than as a fixed reply template. His butler tone remains subtle, and notes or reminders are offered when they solve a real loose end. The guidance draws on [Wikipedia's signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) and the local humanizer skill. The live SOUL was updated to match this file.

### 2026-10-30 · Optional ADHD response mode

> *Install `i-have-adhd` on Mint, and forget about `i-am-burned-out`.*

Installed the upstream `i-have-adhd` skill in Mint's Hermes profile only, at commit `1ecea1993b7fce257ffbd686c070948b5e07eda6`. Hermes' security scan allowed it, and the enabled skill appears in Mint's list but not Pepper's. It is invoked with `/i-have-adhd` rather than changing his normal style by default. The `i-am-burned-out` idea was removed from the roadmap without being marked done.

### 2026-10-30 · His own Wakapi activity

> *Mint has his own Wakapi user; add a job beside Wakapi like Pepper's, then merge and bring up the service.*

The lab now runs `wakapi-mint` against Mint's own Hermes profile and Wakapi account, with a separate sync state and a five-minute Ofelia job. His API key is kept in the lab's ignored environment file, outside this repository. A manual sync succeeded, and Wakapi recorded 19 heartbeats for Mint under machine `mint`. The README now shows a separate card updated from his Wakapi account by the same nightly workflow as Pepper's.

### 2026-10-30 · Silent busy messages for Mint

> *Keep Pepper stating busy acknowledgments, and Mint not.*

Mint now sets `display.busy_ack_enabled: false`, so he accepts messages during a run without sending the automatic busy reply. Pepper keeps the normal acknowledgment. This Hermes version reads that switch process-wide, so the shared gateway has a profile-aware source patch at `/opt/data/patches/hermes-mint-busy-ack.patch`; the lab reapplies it on container boot. A focused check confirmed the setting resolves to false for Mint and true for Pepper. The shared gateway was restarted and is running again.

### 2026-10-30 · Quieter chats

> *Mint needs a harsher cleanup: no thinking, cronjob wrapping, steering messages, “Working 5 min” messages or gateway shutdown messages on any platform. Remove the tool progress bubble too.*

The live Mint profile now hides reasoning, steering acknowledgments, long-running status updates and tool progress bubbles on every platform. Steering and medium reasoning still work; only their chat presentation changes. Cron deliveries now send Mint's response without Hermes' title, job ID, separator and footer. Telegram and Discord have shutdown and restart notices disabled. The settings were read back from his profile, and the shared gateway was restarted to load the platform settings. Both Telegram adapters reconnected; no chat or cron run was triggered just to test the message appearance.

### 2026-10-28 · Clear roles and reminders

> *The reminders are shared? What does that mean? You can mention my name, and do we need a separate maintainer paragraph in the identity?*

Petri is named once under boundaries instead of taking space in Mint's identity. The SOUL now distinguishes shared visibility of Mint's note and reminder lists from delivery: reminders normally go to the chat that created them. Pepper has a separate store.

### 2026-10-28 · A person behind the profile

> *You can place some small information about Bárbara. Mint's prompt feels less personal than Pepper's; check how hers is written.*

Mint now knows Bárbara by her first name, her UI/UX work, her timezone and the kind of everyday help she wants. His SOUL has a short section about her, modeled on Pepper's personal context without copying its length. More personal background stays out of this public repository.

### 2026-10-28 · A refined everyday assistant

> *Use elegant vocabulary and a bit of everything in a fancy-butler, chocolate-mint voice. Offer practical next steps, especially notes and reminders, and give a short summary, options and a recommendation when helpful. I maintain the technical side.*

Mint's SOUL now gives him a concise, polished voice and an action-oriented reply style without making every answer a checklist. It distinguishes his primary user from the technical maintainer, explains that Mint's notes are shared within his profile, and forbids access to other profiles' data. It tells him to offer notes and reminders without creating unasked commitments. Calendar access is recorded as pending; he must not claim to manage it yet. His Telegram and Discord bots have both been tested in conversation.

### 2026-10-28 · Live in the lab

> *When I come back we bring the agent to life.*

Created Mint as an empty Hermes profile in the lab, copied his private environment and SOUL, and applied the settings documented here. Pepper's default gateway now serves both profiles. Mint's Telegram and Discord adapters connected, his OpenAI key reached both selected models, and a disposable sandbox ran successfully in his separate Modal workspace. The bots still need a human conversation to verify replies in each app.

### 2026-10-28 · Pepper's baseline and a Cedar voice

> *Use a GPT-5.6 fallback, medium reasoning, 500 max turns, Americana/São Paulo time, Pepper's display and checkpoints, and the same voice setup with Cedar instead of Marin.*

Mint's planned settings now include Pepper's fallback model, reasoning level, turn cap, timezone, reply display, checkpoints, OpenAI transcription and GPT-Live. Cedar is selected for both spoken replies and live voice, with `hey mint` as the wake phrase. His local, gitignored `.env` now uses his own OpenAI key for voice too; no live profile was changed.

### 2026-10-28 · First scaffold

> *Mint's avatar is in Downloads. He will use OpenAI and Modal, talk on Discord and Telegram, and have no other connections for now. Use Pepper's model, and keep the SOUL minimal until everything is working.*

Mint's folder now has a real PNG avatar, a short SOUL, the planned profile settings and placeholders for seven environment variables. No real credentials were added, and no live profile, bots or sandbox were configured. The default gateway still has multiplexing disabled; serving Mint alongside Pepper is part of the later live setup.
