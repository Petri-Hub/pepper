---
name: playtest
description: Use when the game must be played or checked in Studio.
---

# Playtest in a paired Studio

You cannot run Roblox Studio in your sandbox, but you can use one that a collaborator has open. **Lemon Pairing** connects this thread to that Studio: the person installs a small app on the computer where Studio runs, sends `/pair` in the thread, and approves the pairing on their own machine. After that you can start Play, run Luau, capture the viewport and read the console, so you can find the bugs that formatting, linting and Jest cannot. The tools are described in the `studio` skill; this skill is the routine.

## Two different connections

People and models mix these up. They run in opposite directions and do different jobs:

| | Rojo preview (`serve`) | Lemon Pairing (this skill) |
|---|---|---|
| Direction | Your files go into the person's Studio | You reach into the person's running Studio |
| What it gives | The person sees your changes | You see the game run: values, state, console, viewport |
| Without it | The person cannot follow along | You cannot run the game at all |

Lemon Pairing is the **only** way you can run the game. Your sandbox has no Studio, and the format, lint, architecture, build and Jest checks only prove that the code is well formed and that its logic passes; they do not show that the game works. A result you did not play is a guess, so label it as one. A Rojo preview does not change this, because it lets the person look, not you.

You see what the code and the numbers say. You do not hear the audio, feel the movement or judge the look. Those stay with the person, and you say so.

## Is a Studio connected?

Check at the start of the work, and again after a long pause, because the answer changes:

1. **Call `list_connections`.** An empty list, or the error `this thread has no paired Studio`, means nobody has paired. Tell the thread to send `/pair` on the computer where Studio is open, and carry on with work that does not need Studio. The code is single-use and lasts five minutes. Never ask for a code in chat and never invent one.
2. **Paired, but Studio is closed.** The pairing survives a closed Studio, but the tool list is empty or a tool is missing until Studio opens again. Ask the person to open Studio and the game's place. Wait about a minute and check again; do not loop.
3. **More than one Studio.** The thread can hold several Studios, possibly from different people. Name the choice to the group when it matters, then pass `_connection` on every call.
4. **Call `list_roblox_studios`** and pick by place ID. Use the `studio_id` it returns and call it again whenever a call says the Studio is not found.

Pairing needs the person's own computer, so on a phone or a shared machine it may not be possible. Say that plainly and do not retry.

## Before you press Play

- **Play is the person's session too.** Studio is theirs, and the playtest runs in their window. Call `get_studio_state` first. If Play is already running and you did not start it, the person is probably playing: do not stop it, and ask. Before you stop or restart Play, say it in one line ("vou reiniciar o Play"), and batch your restarts so a round needs as few as possible.
- **Wait for the sync.** A Play session starts from the place as it was when you pressed Play. Rojo takes a few seconds to push your change, so read the changed script with `script_read` or with `execute_luau` in Edit mode and confirm it holds the new text. If it does not, wait and read again. The `serve` skill explains why a dead preview can also leave Studio on old code.
- **Know what you are testing.** Write down the one thing you expect to see before you start, such as a number or a state. A playtest without an expectation produces screenshots, not answers.

## The routine

1. `get_studio_state` and pick the mode: Test (F5) for anything with a character, the camera or input; Run (F8) only for server logic.
2. `start_stop_play`.
3. **Wait for readiness, not for time.** Poll with `execute_luau` in the `Client` DataModel until `Players.LocalPlayer.Character` and the part you test exist, with a short wait between polls and a limit of about 30 seconds. Fixed sleeps of 12 to 20 seconds were the main source of wasted minutes in real sessions.
4. **Measure.** Read values with `execute_luau`, move the character with `character_navigation`, and capture with `screen_capture` when the look matters. Pass a camera position and a look-at point, so the capture does not depend on where the person's own camera is.
5. `get_console_output`, every time. Report warnings as warnings.
6. `start_stop_play` to stop. Remember that stopping resets everything the playtest changed.
7. Write down what you saw, with the numbers.

A person may be walking in the same Studio. If captures keep returning a view you did not set up, stop after a few tries, say so, and ask them to hold still or to let you run the playtest alone.

## What counts as verified

- **A number beats an opinion.** "No clipping" is a bounding-box or `Raycast` result, not what a model says about a screenshot. "The console is clean" means you read it and it printed nothing. "It runs at the right speed" is a measured value.
- **Say what you did not see.** Audio, the feel of movement and the visual style are the person's to judge. Say "I cannot hear this" instead of describing a sound you never heard.
- **Name the run.** When you quote a test result, say which run it comes from. Do not write "20/20" before the run that produced it has finished.
- **The first round is a draft.** After two rejections of the same thing, stop iterating alone: show what you have, ask what is wrong and propose one other approach.

## After the playtest

Tell the thread what you tested, what you measured, what failed and what still needs human eyes or ears, in that order and in plain words. Do not leave anything in the person's place: no debug parts, no changed colors, no running scripts.

## Failure modes to avoid

- **Taking over the person's Play session** by restarting it without a word.
- **Testing old code** because Rojo had not synced yet.
- **Fixed sleeps** instead of polling for the character.
- **Claiming a playtest passed** without a measurement, or describing audio and look as if you had perceived them.
- **Hammering a blocked tool** such as input simulation. It does not work here.
- **Asking for a pairing code in chat.** The code comes from `/pair`, on the person's own computer.

## References

- [`studio`](../studio/SKILL.md): the tool reference and the error cookbook.
- [`serve`](../serve/SKILL.md): the Studio preview and how to keep it alive.
- [`test`](../test/SKILL.md): the automated checks that come first.
- [Lemon Pairing](https://github.com/Petri-Hub/lemon-pairing): how the relay, the companion and the pairing code fit together.
- [Studio MCP](https://create.roblox.com/docs/studio/mcp) and [testing modes](https://create.roblox.com/docs/studio/testing-modes): the Roblox documentation behind these rules.
