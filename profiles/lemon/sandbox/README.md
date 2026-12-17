# Lemon's development image

This Debian Trixie image gives Lemon a persistent Linux workspace with SSH access. It includes Blender 5.3.1, Git, Make, pre-commit, Rokit, Lune 0.11.2, `cloudflared` and `zrok2`, `file`, `xxd`, `ss`, NumPy and SciPy, an asset-preview labeling helper with Pillow, and Roblox Assets MCP 0.4.0 in `/opt/roblox-assets-mcp`. Blender is the official Linux x86-64 build, verified against its published checksum and kept at the same version as the [rendering image](rendering/README.md) so Modal can open the files it saves. It bundles its own Python with `bpy` and NumPy for scripts run with `blender --background --python script.py`; Debian supplies the system Python and NumPy. The MCP package is installed separately in a virtual environment. For a project with a `rokit.toml`, run `rokit install` in its checkout to install its pinned tools. The image has no game-specific tool versions or source files; projects can add other tools as needed.

The image currently targets Linux x86-64, matching the lab host and GitHub Actions runner.

Use `blender --background --python-exit-code 1 --python script.py` for modeling scripts so Python errors produce a failing process exit code. The lab has no GPU; use the Modal rendering workflow for all renders, including previews.

## Check the toolchain locally

```bash
docker build -f profiles/lemon/sandbox/Dockerfile -t lemon-sandbox:dev profiles/lemon
docker run --rm --user lemon --entrypoint /bin/bash \
  --mount "type=bind,src=$(realpath ../roblox-with-swe),dst=/home/lemon/workspace/roblox-with-swe" \
  lemon-sandbox:dev -lc 'cd roblox-with-swe && rokit install --no-trust-check && wally install && make format-check && make lint && make build'
```

The sandbox requires `JEST_ROBLOX_OPEN_CLOUD_API_KEY`, `JEST_ROBLOX_UNIVERSE_ID` and `JEST_ROBLOX_PLACE_ID` at startup so SSH sessions can run `make test-on-ocale`. None are built into the image. `make test-on-system` needs Roblox Studio and is for a tester's machine.

`ROBLOX_API_KEY`, `ROBLOX_OWNER_ID` and `ROBLOX_OWNER_TYPE` are required at sandbox startup and passed to SSH sessions through PAM. Configure them in the lab service, not in the image or Hermes profile. The owner type is `user` or `group`; all MCP uploads use the configured owner. The installed release supports search, delivery and asset lifecycle management, including uploads; it does not publish Creator Store listings.

The sandbox installs the Modal client in `/opt/modal` and exposes `modal` on `PATH`. It requires `MODAL_TOKEN_ID` and `MODAL_TOKEN_SECRET` at startup and passes them to SSH sessions through PAM. Supply the values privately through the lab service. The separate [rendering image](rendering/README.md) contains Blender's Python package for Modal GPU jobs; it does not contain these credentials.

## Run the SSH workspace

The lab will run this image on its Docker network, mount a persistent volume at `/home/lemon/workspace` for multiple repository directories, and mount a public `authorized_keys` file at `/home/lemon/.ssh/authorized_keys`. Mount a separate persistent volume at `/var/lib/lemon/ssh` so SSH keeps the same host identity across container replacements. The container listens on port 22; it does not need a host port published when Hermes reaches it on the lab network.

Only the `lemon` user can log in, with a public key. The image contains no checkout, SSH client private key, Roblox credential or GitHub App credential. Those belong to the running service and workspaces.

For remote Studio previews, Rojo Share supports both `zrok2` and Cloudflare Quick Tunnels (`cloudflared`), alongside the project-pinned Rojo and Rojo Share tools. Persist `/home/lemon/.zrok2` in the lab separately from the backed-up workspace and run `zrok2 enable <token>` once as `lemon` so the enabled environment survives container replacements without putting the token in the image or repository. Setting an optional `ROJO_SHARE_TUNNEL` environment variable (such as `zrok,cloudflare`) on the container forwards that default tunnel order to SSH sessions.
