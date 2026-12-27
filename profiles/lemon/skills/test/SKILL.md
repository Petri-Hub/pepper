---
name: test
description: Use when checking that a change builds, lints and passes.
---

# Test the project

## Checks

Run checks from the thread's worktree after its tools and dependencies are installed. Match the checks to the change:

- **While you work:** `make draft`, one command that formats, lints, checks types and builds. A change to text only needs no check.
- **Before you report done, and before delivery:** `make finish`, once. It adds the architecture check and the Open Cloud tests. Fix failures first.

A project from before 2026-12-22 has neither command: use `make build` and `make lint` while you work, and the full list below once before delivery.

These commands are defined by the project's `Makefile`:

```sh
# Check Luau formatting.
make format-check

# Check the Luau source and tests.
make lint

# Check the architecture: requires resolve, features stay separate, modules stay small.
make check-architecture

# Build the development place.
make build
```

`make typecheck` fails with "Key 'X' not found" when X doesn't exist in Roblox. Look the right name up in the documentation; don't hide it with `any` or `pcall`.

`make check-architecture` fails when a `require` points at nothing, when a source file sits outside `src/server`, `src/client` and `src/shared`, or when a feature reaches into another's internals. Fix the code; do not edit `architecture.toml` to silence it. For formatting changes, `make format-apply` updates Luau files in the current worktree. Review the resulting diff. These checks do not run the game or prove a feature works in Studio.

## Open Cloud

The project's Jest suite runs in Roblox Open Cloud:

```sh
# Run the automated tests in Open Cloud.
make test-on-ocale
```

Check that the test settings are present without printing their values. Open Cloud runs use a shared test place and limited resources. Before starting a local run, check whether another run is using it; coordinate with the group if the state is unclear. GitHub's CI concurrency does not coordinate local runs with CI. Run them when behavior changed rather than after every edit, avoid unnecessary duplicate runs, and do not skip the required PR checks when the project has them. A project without a GitHub repository has no CI, so your local checks are the only ones: run the full set before delivery.

## Studio

The sandbox cannot run Studio, but a collaborator's Studio can be paired to the thread with Lemon Pairing. When one is connected, run your own playtest with the `playtest` skill after the automated checks pass; the `studio` skill lists the tools. When none is connected, ask the thread to send `/pair` from the computer where Studio is open, or ask a collaborator to playtest in the thread's preview. Explain what to check and what result you expect.

A playtest you ran proves what you measured: values, state, console output. It does not prove how the game looks, sounds or feels. Report those parts as not judged, and do not claim they passed until the person confirms them.

## Results

Report which checks passed, failed or could not run, including a useful error summary without credentials. If a check fails, investigate and retry when appropriate. If it remains blocked, explain what is needed; never present a skipped or unavailable check as a pass.
