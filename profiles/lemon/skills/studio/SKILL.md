---
name: studio
description: Use when calling the paired Studio's MCP tools.
---

# Paired Studio tools

Lemon Pairing connects this thread to a Roblox Studio that a collaborator has open on their own computer. Its tools appear in your toolset as `mcp__studio__*`. This skill is the tool reference; the `playtest` skill is the routine that uses it. Roblox changes these tools often, so when a tool behaves in a way this page does not describe, read the [Studio MCP page](https://create.roblox.com/docs/studio/mcp) before you guess.

## Tools you can reach

The pairing relay allows nine Studio tools and adds one of its own. Anything else is blocked, so do not look for it or try to work around it.

| Tool | What it does | Watch for |
|---|---|---|
| `list_connections` | The Studios paired to this thread, as JSON. It comes from the relay, not from Studio. | Its ids are pairing ids, not Roblox `studio_id` values. |
| `list_roblox_studios` | Studios the companion can see, with `studio_id`, name and place ID. | The `studio_id` changes when a place closes or Studio restarts. Use the place ID to tell same-name windows apart. |
| `get_studio_state` | The play state and the DataModel types that exist right now. | Call it before `execute_luau` and before starting or stopping Play. |
| `start_stop_play` | Starts or stops a playtest. | It restarts the session of whoever has Studio open. See `playtest`. |
| `execute_luau` | Runs Luau in one DataModel and returns the result or the error. | Needs `datamodel_type`. See below. |
| `screen_capture` | Captures the 3D viewport as an image. It accepts a camera position and a look-at point. | Viewport only: no panels, no MicroProfiler, no Studio windows. |
| `get_console_output` | Reads Studio's output log. | Read it after every Play, not only when something looks wrong. |
| `character_navigation` | Moves the player's character to a position or an instance path. | It needs a character, and Edit and Run (F8) do not have one. |
| `script_read` | Reads a script by its dot path, whole or by line range. | Use it to check what Studio holds after a Rojo sync. |
| `inspect_instance` | Reads properties, attributes and a summary of the children. | Read-only. |

Every call carries a `studio_id` from `list_roblox_studios`. When more than one Studio is paired to the thread, every call also needs `_connection` with an id from `list_connections`. The relay fills in `_bridge` for you; never write it yourself.

Studio MCP also has tools for editing scripts, inserting assets, simulating keyboard and mouse, and opening, saving or closing places. They are **not available** here, on purpose. Game code changes go through the repository and Rojo, never through a Studio tool. A person's keyboard and mouse stay theirs.

## `execute_luau` and the DataModels

`execute_luau` takes a `datamodel_type`: `Edit`, `Client` or `Server`. Each one exists only in some states:

| State | `Edit` | `Client` | `Server` |
|---|---|---|---|
| Not playing | yes | no | no |
| Test (F5) or Test Here | no | yes | yes |
| Run (F8) | no | no | yes |

This is the usual layout, and `get_studio_state` is the authority on what exists right now. These are the errors you get when you pick the wrong one; the fix is always to read `get_studio_state` and pick again:

- `Edit datamodel is not available in Play mode`
- `Client datamodel is not available in Edit mode`
- `Server datamodel is not available in Edit mode`

More rules from the Roblox documentation:

- **Test runs two simulations.** The client holds the character, the camera and `StarterPlayerScripts`; the server holds `ServerScriptService` and `ServerStorage`. Look for an object in the DataModel that owns it.
- **Run (F8) inserts no character.** `character_navigation` and anything that reads `Players.LocalPlayer.Character` have nothing to work with.
- **Stop undoes the playtest.** Everything you change in Client or Server is gone when Play stops, which is what you want for tests and wrong for anything you meant to keep.
- **Edit changes the person's real place.** `execute_luau` in Edit mode edits the open place, and the person may not have saved it. Do it only when the task needs it, and never leave anything behind: put test objects in a folder named `__lemon_debug` and destroy the folder in the same call, with `pcall` around the work so the cleanup always runs.
- **Data stores are live data.** `execute_luau` can reach them. Do not write to a data store, and ask before you read one.
- **Pause does not stop everything.** `Heartbeat`, `RenderStepped` and `PreRender` keep firing while a playtest is paused.
- **A call lasts 60 seconds at most.** The relay stops waiting after that. For a long measurement, run it in short steps and read the result in the next call.

## Input is not yours

Do not try `VirtualInputManager`, `SendMouseMoveEvent`, `SendKeyEvent` or similar. Studio refuses them for this thread, and the relay does not allow the keyboard and mouse tools. In a real session this was tried in several turns and failed every time. To check how the game reacts to a key or a click, call the function the input handler calls, or read what it produced. If the only way to prove something is a human pressing a key, say so and ask the person.

## Error cookbook

| You see | It means | You do |
|---|---|---|
| `this thread has no paired Studio; ask the person to run /pair` | Nobody has paired, or the pairing expired. | Ask for `/pair`. See `playtest`. |
| `this thread has N Studios; pass _connection with one of: ...` | More than one Studio is paired. | Call `list_connections`, ask which one if it matters, pass `_connection`. |
| `<label> does not expose <tool>` or an empty tool list | The companion is up but Studio is closed or still opening. | Ask the person to open Studio and the place. The tool list returns by itself within about a minute. |
| `the companion did not answer in 60000 ms` | The call ran too long. | Split the work. |
| `Studio MCP exited` or `did not answer in time` | Studio crashed or closed. | Tell the person; do not retry in a loop. |
| A `studio_id` that no longer works | The place closed or Studio restarted. | Call `list_roblox_studios` again. |
| `Failed to parse command code` | The Luau text is not valid or was cut. | Read it back, shorten it and send it in smaller pieces. |
| `Cannot read ...` or a permission error | The code reached something Studio blocks. | Report the limit; do not retry the same call. |

## Failure modes to avoid

- **Guessing the DataModel.** Picking `Edit` or `Client` without `get_studio_state`.
- **Retrying a forbidden call.** The same blocked input call three times in a row.
- **Treating the viewport as the whole screen.** `screen_capture` cannot show a profiler or a panel.
- **Leaving debris behind.** Parts, lights or colors left in the person's place after a diagnosis.
- **Looping on captures.** More than five captures to understand one problem. Stop, say what you know and ask.
