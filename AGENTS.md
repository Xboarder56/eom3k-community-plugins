# AGENTS.md

Notes for coding agents and human contributors: what [README.md](README.md) and the code do not
show at a glance. These are plugins for the Edge-o-Matic 3000, which drives a motor, Bluetooth
toys and other outputs on a person. A plugin can start a motor, an e-stim unit or a lock timer,
and it runs inside the device.

## Layout

| Path | What |
|---|---|
| `drivers/<name>/`, `features/<name>/` | A plugin that controls hardware (a Bluetooth toy's is `@type "ble_driver"`); one that changes how the device behaves |
| `plugin.mtp`, `listing.json`, `tests/*.test.mtp`, `README.md` | In a plugin's folder: the source, what the list says of it, its tests, notes for users |
| `EVENTS.md` | Every event a plugin can use, who gets it, and examples |
| `api/eom3k-*.json` | The plugin functions of each firmware version: copies of the firmware build's `plugin-api.json` |
| `tools/compact_plugins.py`, `tools/plugin_index.py` | Make the install files and the plugin list |
| `tools/plugin_memory/` | Measures what a plugin takes of the device's memory, with the firmware's own loader |
| `tools/ble_emulator/` | Pretend Bluetooth toys on a Mac, for a real device to connect to |

## Commands

```sh
npm i -g @maustec/mt-sdk@$(cat .mt-sdk-version)   # the version CI uses
mt-sdk build                                      # every <plugin>/dist/plugin.json
mt-sdk test                                       # every tests/*.test.mtp
mt-sdk package --dry-run                          # checks names and versions, writes nothing
python3 tools/compact_plugins.py dist/install     # install files; fails over the size limit or without a listing.json
python3 tools/test_plugin_index.py                # tests of the list tool
python3 tools/plugin_index.py build dist/site     # the list (index.json, device.txt); dist/site must be new or empty
```

CI runs these steps on pull requests and on pushes to `main` (`.github/workflows/ci.yml`). For the
list's memory figures it also builds a measuring program (`tools/plugin_memory/build.sh <file>`:
needs the network and a gcc that makes 32-bit programs), which `plugin_index.py build` takes as
its last argument. None of this contacts a device. `tools/ble_emulator` is for a real device: use
it only when the owner asks.

## What a push publishes

- **Every push to `main` publishes** a few minutes later: the `plugins-latest` release (the
  README's download links) and the plugin list on GitHub Pages. Devices with firmware 2.1.3 or
  newer install and update from that list (Browse plugins on the web page, Update > Update Plugins
  on the screen). There is no test channel. So agents commit locally, and do not push, tag or open
  a pull request unless the owner asks.
- **An update is installed without its warning being shown again,** by "Update all" and by the
  device itself, unless the warning is new or the plugin asks for more permissions. If a change
  alters what a plugin does to an output, change its `warning` too, so that every user reads it.
- **The list's address is built into the firmware.** Do not rename or move the repository or turn
  its Pages off. A change to the list that older firmware cannot read needs a new `format`
  (README, "The list's address").
- A tag `<plugin-name>-v<version>` publishes a release of that one plugin (`release.yml`).

## Rules that are easy to break

- **Edit `plugin.mtp`, never `plugin.json`.** `plugin.json` is build output: CI rejects one next to
  a `.mtp`, and git ignores `dist/`. Only `features/hello-world` and `features/brainfuck` have no
  `.mtp`: there `plugin.json` is the source.
- **The comment above a setting is its name on the screen** (its `label` in the built file). Write the
  setting's name there and nothing else; explain it in the README or at the top of the file.
- **Raise `@version` with every change to a plugin:** an update is offered only for a higher one.
- **Every plugin with a `plugin.mtp` has a `listing.json`,** with exactly `list` and `warning`. The
  warning is what a user must know before installing. "Untested on real hardware" stays until
  someone has tried the plugin with that hardware and the owner says so.
- **A plugin that needs the community firmware says so first:** its README starts with the note that
  `features/dynamic-round-limits/README.md` has (version, link to the firmware's latest release), and its
  row in the main README links it too. When `@platforms` changes, change both.
- **A plugin that acts by itself ships turned off** (`bool enabled = false`). A Bluetooth toy's
  driver may be on: it does nothing until the user connects the toy. Every plugin stops what it
  started when it is turned off, unloaded or its toy disconnects. A handler ends at its first
  error: put the stop where an error cannot skip it.
- **Never wait in a handler.** `delay` holds up the device's control loop, not only the plugin.
- **Do not lean on what only newer firmware does,** unless `@platforms` names that firmware. Before
  2.1.3 nothing caps `delay`, nothing stops the motor of a plugin that keeps failing, and a toy
  with two motors can miss one of its stops. Older firmware loads any plugin and says nothing: a
  function it does not know ends the handler, and the motor may stay on.
- **The language has traps that give no error.** `doc/PluginHostAPI.md` in the firmware repository
  lists them (the README links it). Met most often: numbers are 32-bit floats, a function cannot
  calculate straight into a plugin variable, and a call without its permission ends the handler
  with no message.
- **Size and memory are the device's limits:** `INSTALL_MAX` in `tools/compact_plugins.py`, and the
  `memory` CI measures for the list. A plugin that grows may no longer load next to the others.
- **Two things follow the firmware.** `tools/plugin_memory/build.sh` names the firmware's runtime
  commit and `MTA_` switches: change them with it, or the figures are not the device's. A firmware
  release with new plugin functions or events needs its manifest in `api/`, and new events a line in
  `EVENTS.md`.
- **Maus-Tec's own plugins stay as they are, apart from fixes** (the README promises it). For
  another maker's device, say that the plugin is unofficial, and do not copy the maker's code.
- **Do not commit** addresses of real devices (network or Bluetooth), Wi-Fi names, passwords,
  people's names, or anything from a recording of a real session. Examples use made-up values.

## Plugins together

Users run several plugins at once, and a plugin hears what the others do as if the user had done it. On
2026-12-27 a lock plugin and Dynamic Round Limits, each fine alone, started the lock 37 times in three simulated
hours after one press of AUTO. So:

- **`mode_set` 1 is not always the user.** `start_automatic_control` sends it too. What begins something for the
  user (a game, a lock, a count, a time limit) begins with `session_start` (firmware 2.1.3-rc.4 and newer), which
  comes only when a person did it. Without that event: only when mode 1 comes after mode 0. Mode 2 and then 1 is
  another plugin's rest: the session goes on, and nothing is counted from the start again.
- **An end is an end.** What ends a session goes to manual mode and looks once more that the device is there:
  another plugin may have taken the motor in between, and would start automatic mode again.
- **The motor can be taken at any moment.** Before you take it: did another plugin just do so, at the same denial
  (`mode_set` 2 without your own request)? While you have it: is the speed still the one you set? If not, let go
  of everything and start nothing.
- **Never start automatic mode unless your own rest is still running.**
- **Everything that locks, runs the motor or adds time has a longest time of its own,** counted from the user's
  AUTO, that no event of another plugin can set back.
- **The order in which plugins load is not fixed,** and handlers of one event run in that order. Try both.
- One plugin at a time for a rest, for the speed scale, and for what happens after the goal (a lock's finish phase,
  Post-Orgasm Torture, Edge Goal). Say in the README with which others it does not go.

Tests with mocks show one plugin alone. Before a release run the plugin together with each lock, Dynamic Round
Limits and Post-Orgasm Torture on the firmware's own code, in both orders, for some simulated hours after one
press of AUTO, and count: how often did the lock start, how long was it closed, did the motor and the session end?

## Reviewing a plugin

- What can it switch on, and what switches that off at every end: turned off, removed, updated, toy
  disconnected, a handler error, STOP on the device, a mode change, a restart of the device?
- What does the toy or machine do once the device is gone or the link drops? The README and the
  warning must say it (the Mercury 1000 keeps running).
- Does it need each permission it asks for? With `net:http`: what does it send where, and does it
  skip the certificate check (`flags` 1)?
- What happens on the oldest firmware its `@platforms` allows?
- What does it do next to a lock plugin and next to one that rests ("Plugins together")?
- Do the tests cover stops and failures? They run against mocks: they show the plugin's logic, not
  what a toy does. Until someone has tried the hardware, the warning says so.
