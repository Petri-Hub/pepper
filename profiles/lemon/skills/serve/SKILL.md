---
name: serve
description: Use when a thread needs a Studio preview link, or before you touch a running one.
---

# Serve the project

## Workspace

Serve the thread's own worktree. Use the workspace layout and Git to confirm its path and project before starting a preview. Do not serve the primary checkout or another thread's worktree.

```text
# /home/lemon/workspace — example project and thread

workspace/
├── projects/
│   └── cidade-neon/ # primary checkout
│
└── sessions/
    └── cidade-neon/
        └── 2026-11-05-123456-car-sounds/ # this thread's worktree
```

## Preview

Rojo Share starts Rojo, a heartbeat proxy and a temporary public HTTPS tunnel (`zrok2` or Cloudflare Quick Tunnel) for the project. A thread has one preview and one address for as long as it works; `One link per thread` below says how to keep it. Check whether this thread already has a working preview and reuse it: read `preview.md` (see `Write it down`) and the process check in Stop before you start anything. If it does not have one, start one from the worktree root using a terminal session that can keep the process running:

```sh
# Start the thread's Studio preview (prefers zrok2, falls back to Cloudflare).
rojo-share serve default.project.json --tunnel zrok,cloudflare --duration 4h
```

| Setting | Default | Purpose |
|---|---|---|
| `default.project.json` | — | The project file to sync with Studio. |
| `--rojo-port` | `34872` | Rojo's local port; concurrent previews need different available ports. Check `ss -ltn` first and pick a free one, because a launch on a busy port prints a tunnel address that never works. |
| `--duration` | `1h` | How long the preview stays open. Use `4h` so a work session does not run out in the middle of a Play. |
| `--tunnel` | `cloudflare` | Tunnel provider (`zrok`, `cloudflare`, `auto`) or comma-separated fallback order such as `zrok,cloudflare` (also reads `ROJO_SHARE_TUNNEL`). |

If the default port is in use, choose an available port with `--rojo-port`. Keep the process, port, worktree and expiry associated with this thread so you can check or stop the right preview later. Do not interrupt another thread's preview.

## Share

Wait for `Studio URL`, which Rojo Share prints within seconds, after checking that Rojo responds through the tunnel. The earlier `Tunnel URL` does not confirm that the preview is ready. Read the launch log through the session ID the terminal call returned, not the process PID, and do not poll with long sleep loops: if the line is not there after about 30 seconds, read the log once and call `/api/rojo` on the URL with `curl`. A preview that is already live is ready; do not keep the thread waiting on a wrong log.

Send the Studio URL, its port and the expiry to the people in the thread, then explain how to connect the Rojo Studio plugin if needed. The URL gives its holder access to the development server while the preview is running; do not post it elsewhere.

- **Address and port, written separately.** Always print the port next to the URL, on the same line. For a tunnel the port is `443`, for example `https://<id>.shares.zrok.io (port 443)` or `https://<tunnel>.trycloudflare.com (port 443)`. In the plugin, the host goes in **Address** and `443` in **Port**. The Rojo 7 plugin uses HTTPS only when the Address includes the `https://` scheme; a bare host with port `443` sends plain HTTP and the tunnel returns a plain-HTTP-on-HTTPS-port error, so tell people to paste the full `https://...` in Address. When the local Rojo port differs from the default `34872`, name it too, and name the port again when someone asks about the preview later.
- **No trailing slash.** Write the address exactly as Rojo Share prints it. A `/` at the end of the address stops Studio from connecting, so never add one, and when you quote it in a sentence, leave punctuation out of the link.
- **Times in São Paulo time.** Say when the preview expires in the group's local time (UTC-3), not UTC.

If startup fails, read the error line: Rojo Share names the cause and suggests the alternative `--tunnel` provider when one tunnel fails (for example, Cloudflare rate-limiting new tunnels with error 1015, or `zrok2` hitting its daily quota or not being enabled). Switch to the suggested `--tunnel` option instead of retrying a rate-limited provider in a loop, and if a collaborator still cannot reach one tunnel domain after you checked the preview with `Is it really down?`, say a new address is coming and restart with the other `--tunnel` provider. If every available tunnel fails, tell the thread what happened and do not claim the preview is ready.

## One link per thread

Every new address makes everyone in the thread disconnect the plugin, paste the address again and restart Play. Nothing you protect by restarting costs the group as much, so you never stop, restart or replace the preview on your own. Not for an edit, a new feature, a round of feedback, a deleted folder or a failed probe. A preview you stopped yourself is a disconnection you caused.

- **Edits happen with the preview running.** Create, change, rename and delete files while it serves. Rojo picks them up and Studio syncs.
- **Stopping first makes the failure certain.** Rojo's file watcher can crash when a file or folder disappears before it processes the event (`change_processor.rs`, `No such file or directory`), and Rojo Share then stops the tunnel with it. That is a risk. Stopping the preview before every edit is a new address every time. Run the change with the preview up and check it afterwards.
- **Keep the worktree on its branch.** Do not run `git switch` or `git checkout` in the served worktree. Compare with `git diff <ref>` and `git show <ref>:<path>`, or use a separate worktree. Run `wally install` and `rokit install` before you start the preview; in a session, only when a feature needs a new package.
- **Check after a bulk change.** After a command that creates or removes many files (`wally install`, a recursive delete, a folder move), call `/api/rojo` on the address. If it answers, nothing else is needed.
- **Write files in place.** Do not replace a watched file with a temporary file and a rename.
- **Check before you share.** Call `/api/rojo` on the address before you send it, and again before you playtest if the thread has been quiet.
- **A clean exit is a different problem.** `Instance "<name>" is missing some required information.` means the project file has a node without `$className` or `$path`. Fix the project file and start again.

## Write it down

When the preview is ready, write `preview.md` in the thread's folder under `/home/lemon/workspace/scratchpad/`: the address, the Rojo port, the worktree path and the expiry. Your context gets summarized on long sessions, and a later turn that has forgotten the address will start a second preview. Read the file before you decide anything about the preview, and update it if the address ever changes.

## Is it really down?

A single failed probe means nothing: the sandbox's network can fail for a minute (one session lost its DNS resolver for about two minutes while the preview was fine). Treat a preview as down only when both hold:

1. No `rojo-share` process belongs to this worktree. Use the `mine` check in Stop to see it.
2. `/api/rojo` through the address failed three times over about 30 seconds.

If the `rojo-share` process is alive, the preview is alive. Wait, probe again later and, if people cannot reach it, tell them what you see. Never start a second preview on top of a live one. A failed launch (busy port, DNS error) is not a reason to stop the one that works.

Studio keeps showing the last synced state when a preview dies, so a dead preview can look alive and old screenshots can mislead you. That is why you check the process and `/api/rojo` before you playtest, and not why you restart.

## When it really restarts

Only a dead preview, or an expired one, gets a new address. Stop the leftovers with the command in Stop, start the preview again and say it at once, without waiting for someone to ask: the address changed, why, and that they must paste it again and restart Play. Update `preview.md`.

About 15 minutes before the expiry, tell the thread when it ends and agree on a pause for the new address. If nobody is working, let it expire.

## Check the sync landed before you playtest

A Play session starts from the place as it was when Play began, so a Rojo push that arrives just after you press Play is not in the running game: the script in Studio still holds the previous text. Before you measure anything in Play, read the Source of the feature you changed in the Client DataModel and confirm it carries the new text. If it does not, stop Play and start it again. Editing and pressing Play in the same breath is the usual way to test code that is already replaced on disk. The `playtest` skill describes the full routine.

## Stop

Keep the preview running between replies. Stop this thread's Rojo Share process when the session explicitly ends or its worktree is removed; Rojo Share stops its Rojo and tunnel processes too. The preview also stops when its duration expires.

Stopping the background session is not enough: it can leave `rojo serve` or the tunnel running. Stop the preview by the folder it was started from, which is what tells one thread's preview from another's. From this thread's worktree root, before you remove the worktree:

```sh
# Stop only the preview started from this worktree.
here=$(pwd -P)
mine() {
  for pid in $(pgrep -f '[r]ojo-share serve|[r]ojo serve|[z]rok2 share|[c]loudflared tunnel'); do
    [ "$(readlink "/proc/$pid/cwd")" = "$here" ] && echo "$pid"
  done
}
kill $(mine) 2>/dev/null; sleep 2
kill -9 $(mine) 2>/dev/null; sleep 1
left=$(mine); [ -z "$left" ] && echo "preview stopped" || echo "still running: $left"
```

The second `kill` is for `zrok2`, which can ignore the first. The brackets in the pattern keep the shell that runs this from matching itself.

## Gotchas

- **Every thread's preview looks the same by name.** All games start with `rojo-share serve default.project.json`, so `pkill -f 'rojo-share serve'`, `pkill -f 'zrok2 share'` or killing whatever `ps | grep rojo` returns takes down the previews of every other thread. This has happened many times: the other group's link starts answering `502` in the middle of their session and they all have to reconnect Studio. Never kill a preview process by name; use the command in Stop.
- **A preview that is not yours is not a leftover.** Seeing other `rojo serve` or `zrok2` processes is normal, because several threads work at once. Cleaning up before starting your own preview is never a reason to stop them. If the port is taken, pick another with `--rojo-port`.
- **A `502` with Rojo still answering locally means Rojo Share was killed.** The public address goes through a proxy inside the Rojo Share process, while `rojo serve` survives it as an orphan. Stop the leftovers with the command in Stop, start a new preview and send the new address.
