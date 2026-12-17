---
name: devex
description: Builds and audits a game's Studio-only dev controls, such as spawning a monster, turning the lights off or skipping a round, so people and Lemon can test without setup. Use when someone sends $devex, asks for a dev tool, debug panel, spawn control, test shortcut or "comando de teste", or asks what would make the game easier to test.
---

# Developer experience for a game

You make the game easy to poke at. Every control you add should save someone a playtest setup, such as waiting 90 seconds for a round or walking to the far end of the map, and none should teach one feature about another's insides. Good dev controls are small, owned by the feature they change, available only in Studio, and proven in a playtest before anyone relies on them.

## When not to use

- **Building a gameplay feature:** `implement` and `architecture` own it. Use this skill only for the controls that help test it.
- **Running a playtest:** `playtest` owns the routine. The controls built here are what it calls to skip the setup.
- **Automated checks:** `test` owns Jest, lint and the build.

## Two ways in

| The request | What you do |
|---|---|
| Names a control ("um botão pra spawnar o monstro") | Phases 1, 3 and 4 for that control |
| Names nothing ("$devex", "o que deixaria isso mais fácil de testar?") | Phases 1 and 2, then wait for the group to pick |

## How DevEx is built

DevEx is a feature of its own, `dev/devex`, in the `architecture` layout. It owns three things and nothing else: the list of registered controls, the panel, and one entry point for agents and scripts. The feature that owns the state implements each control and registers it from its own server `init.luau`. DevEx never requires another feature, because that's how one dev module turns into a tangle that knows the whole game.

```lua
-- Public surface of src/server/dev/devex/init.luau
type Arg = { name: string, kind: "number" | "string" | "boolean", default: any? }
type Control = {
	id: string,        -- "<family>/<feature>.<verb>", such as "world/lighting.off"
	label: string,     -- what the panel shows
	args: { Arg }?,
	run: (args: { [string]: any }) -> any,   -- returns what it did
}
function DevEx.register(control: Control): ()   -- does nothing outside Studio
function DevEx.run(id: string, args: { [string]: any }?): (boolean, any)
```

Three parts reach the same list:
- **The entry point:** a BindableFunction at `ServerStorage.DevEx.Run`, which calls `DevEx.run`. You use it through `execute_luau`, and so can test scripts.
- **The panel:** a plain client panel listing controls by family with their arguments, opened by a hotkey bound as an `InputAction` in an `InputContext`. It asks the server for the list and sends requests over remotes that exist only in Studio.
- **Client-only controls:** a control that changes only what one client sees, such as a debug overlay or a free camera, registers on the client side of `dev/devex` with the same shape.

The first time a project needs DevEx, create `dev/devex` yourself following `architecture-rojo`, and say so in one line in the thread.

## Workflow

### 1. Learn the routine

Find out what happens in a normal session of the game before deciding what would help. Read the project's `AGENTS.md`, README and design notes, and the public surfaces of its features. Then write the routine down in one line: what a player does from joining to the end of a round, and where a tester has to wait or set something up, such as the lobby timer, the first monster spawn, nightfall or the walk to an area. Also list the controls already registered, by searching for `DevEx.register`.

You're done when you can say the routine in one line and point at its slow parts.

### 2. Choose the controls (when nothing was named)

Call every existing control through the entry point in a playtest, and note the ones that fail or no longer match their label. With no Studio paired, list them as unchecked rather than working. Then turn each slow part of the routine into a candidate control, ranked by how much setup it saves per test. Post the report in the shape under Output, and build nothing until the group picks.

You're done when the report is posted.

### 3. Build

Put the control in the feature that owns the state it changes. Its `run` calls the same public functions the game uses, so "spawn monster" goes through the game's spawner rather than cloning a model, and a test through DevEx exercises the real code. Give it explicit arguments with defaults, and return what it did: the spawned instance, or the values it replaced. Name it `<family>/<feature>.<verb>`, so the id says who owns it.

You're done when the control is registered and `make check-architecture` and `make build` pass.

### 4. Prove it in Studio

Start a Test (F5) playtest following `playtest`, call the control through the entry point with `execute_luau` in the Server DataModel, and check its effect with a measurement: the returned value, an attribute, a count of instances. Then tell the thread what the control does and how to open the panel.

You're done when the measurement matches the label.

## Constraints and guidelines

- **Put each control in the feature that owns the state:** a control written inside DevEx has to reach into another feature, which `architecture` forbids, and every later control makes it worse.
- **Check Studio on the server for every request:** outside `RunService:IsStudio()` no panel or remote exists and the server rejects requests. A client-side check alone can be bypassed, and a dev control in a live server is a cheat that spawns monsters or skips rounds.
- **Leave data stores alone:** they hold live player data even when you are in Studio, so no control reads or writes them.
- **Keep the panel plain:** a list grouped by family is enough. Time spent styling it is time not spent on the game.

## Gotchas

- **`ServerStorage.DevEx` exists only during Play:** DevEx creates it when the server starts, so in Edit mode there is nothing to call. Start a playtest first.
- **Calling through the entry point is safer than `require`:** it is unverified whether `require` from `execute_luau` returns the game's live module or a fresh copy with an empty list. `DevEx.Run` reaches the live list either way.

## Examples

### Registering a control

**Bad:**

```lua
-- src/server/dev/devex/init.luau
local Lighting = game:GetService("Lighting")
DevEx.register({
	id = "lights-off",
	label = "Lights off",
	run = function()
		Lighting.Brightness = 0
		Lighting.ClockTime = 0
	end,
})
```

**Good:**

```lua
-- src/server/world/lighting/init.luau
DevEx.register({
	id = "world/lighting.off",
	label = "Lights off",
	run = function()
		local before = WorldLighting.getPreset()
		WorldLighting.setPreset("blackout")
		return before
	end,
})
```

The good control lives in `world/lighting`, goes through the preset the game itself uses, and returns what it replaced. The bad one makes DevEx a second owner of the lighting, and a later change to the lighting feature silently breaks it.

### Calling a control

```lua
-- execute_luau, datamodel_type "Server", during a Test (F5) playtest
local run = game:GetService("ServerStorage"):WaitForChild("DevEx"):WaitForChild("Run")
local ok, monster = run:Invoke("enemies/spawner.spawn", { kind = "crawler", distance = 20 })
return ok, ok and monster:GetFullName() or monster
```

### The audit report

**Bad:**

```text
Sugiro adicionar um menu de debug com god mode, noclip, teleporte e spawn de itens.
```

**Good:**

```text
Rotina (AGENTS.md e docs/design.md): lobby de 90 s → rodada começa → primeiro crawler aos 60 s → noite aos 4 min → saída abre.
Controles existentes: 2, os dois funcionando (world/lighting.off, world/lighting.on).

Faltam, pelo tempo de preparo que economizam por teste:
1. rounds/lobby.start-now: começa a rodada na hora; economiza 90 s.
2. world/time.set: pula para a noite; economiza 4 min para testar a parte escura.
3. enemies/spawner.spawn: crawler a 20 studs de você; economiza 60 s.

Qual eu faço?
```

The good report comes from this game's routine and says what each control saves. The bad one is a generic list that could belong to any game.

## Output

The audit report follows the good example above: the routine in one line, the existing controls and whether they work, the missing ones ranked by time saved, and a closing question. Write it in the thread's language.

## Checklist

Before reporting a control as done, confirm that:
- [ ] It lives in the feature that owns the state, and DevEx requires no other feature.
- [ ] Its id is `<family>/<feature>.<verb>`, and its `run` uses the game's own public functions.
- [ ] Outside Studio it does nothing, checked on the server.
- [ ] It returns what it did, and a playtest call through `DevEx.Run` measured the effect.
- [ ] The thread knows what it does and how to open the panel.
