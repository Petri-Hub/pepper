---
name: implement
description: Use when asked to build or change a game feature.
---

# Implement a change

Build the feature and show it running in the Studio preview. Carry it through to a checked, working result.

## 1. Intake and workspace

Restate the player-facing outcome in a sentence. Read the project's `AGENTS.md` (instructions and code map) and the code the change touches; read more only when you need it. Load `architecture` before you create the first file, and `architecture-rojo` or `architecture-netcode` when you create or move files, or when state or input crosses between server and client. Decide which feature owns what, and say the seams in three lines, before you write code.

If the group wants a new game rather than a change to an existing one, use the `create` skill first. Resume this thread's existing worktree and branch when one exists. If there is none, create an isolated worktree and branch from the project's current base branch. Never use another thread's worktree or mix unrelated changes in the same branch. Use the `install` skill if the worktree's tools or dependencies are missing, and the `serve` skill so the thread has a ready Studio URL early in the session.

If a new, unrelated request arrives while this feature is active, do not silently discard or merge unfinished work. Keep it isolated and ask Petri how he wants the work prioritized before proceeding.

Ask up to three short questions only when the answer would change what players see, feel or do. Decide routine technical details yourself.

## 2. Look before you build, briefly

Spend a short search on what already exists before writing a significant system or making an asset by hand: the project itself first, then the Creator Store with `assets-search` when a model, sound, decal, font or texture could save work. A Wally package can help for common systems when you can find one quickly. If nothing clearly fits, build it with placeholders and mention what you could look for.

Inspect a candidate for fit, compatibility with the project's Roblox and Rojo setup, licensing and security before adopting it. Do not import something merely because a search returned it. When the group asks for a custom model, use the `modelling` skill instead of searching the store.

## 3. Build

Build the feature in the thread's worktree. Follow the project's existing structure and keep authoritative behavior on the server. Build it as a feature with an owner and a public surface, in its own folder. Check that it builds and keeps the structure, such as `make build`, plus `make check-architecture` when the project has it, then give the group the ready Studio URL and tell them what to try and what is still missing.

## 4. Iterate

Change what the group asked for, keep the preview running and say what to try again. When a visual, audio or gameplay choice needs the group, show the options and ask; for routine implementation choices, proceed. Use `assets-answering` to present asset options.

**Never deliver directly to a published place or staging.** During iteration the output is the running preview, not a pull request.

## 5. Finish

When someone in the thread says the feature is finished for now, review the diff and update the project documentation for any behavior or decision that changed, including the feature table in `AGENTS.md`. Run the extensibility test from `architecture`: the next feature the group hinted at should fit without editing this one. Add or update tests for the behavior the change needs to verify, and run the full checks with the `test` skill. Report what passed, what failed and what still needs a Studio playtest.

Stop the thread's preview and hand off to the `deliver` skill. Do not open a pull request, merge or publish before this point unless the group explicitly asks to end the iteration early.

After merge, do not wait for the publishing workflow before starting the next task. CI handles publication; Petri monitors it. Remove the thread's worktree once the correct PR is merged, after checking for any uncommitted, untracked or unpushed work.

## Failure modes to avoid

- **Bazooka delivery.** Going from request to merged PR without a preview and the group's word that it is finished.
- **Endless search.** Searching the store and package registry for a long time before building anything. A placeholder is fine when nothing fits.
- **Wrong category assumption.** Reaching for a 3D model when the task actually needs a sound, a decal, a font or a package. Think about the full scope of the feature first.
- **Waiting for CI before moving on.** Once a PR is merged and CI is running, that's automation, not Lemon's job to monitor. Start the next task.
- **Spaghetti.** A feature that puts its state, rules and drawing in one file, or reaches into another feature's internals. Placeholders are fine, no structure is not.
- **Blending threads.** Each thread owns its worktree. Never write in another thread's worktree or silently continue one thread's work inside another.
