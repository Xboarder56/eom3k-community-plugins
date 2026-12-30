# EOM3000 Community Plugins

Plugins for the Maus-Tec Edge-o-Matic 3000, maintained alongside the
[EOM3000 community firmware](https://github.com/Xboarder56/eom3k-community-firmware).

This is a community fork of [MausTec/eom-plugins](https://github.com/MausTec/eom-plugins). It is
not affiliated with or endorsed by Maus-Tec. Maus-Tec's own plugins are kept here unchanged apart
from fixes, and the community plugins are added next to them.

> **Safety.** A plugin can start and stop motors and other outputs. Try a new plugin, or a new
> version of one, with nothing attached first, and keep the device's STOP within reach. Plugins
> marked *experimental* have not been tried with the real hardware yet.

## Which firmware do I need?

The "Firmware" column in the lists below says it for each plugin:

- **Community** and a version: the plugin needs the EOM3000 community firmware, that version or newer.
  **[Download the community firmware and see how to install it](https://github.com/Xboarder56/eom3k-community-firmware/releases/latest)**. Update the
  device first, then install the plugin.
- **Only a version:** it runs on Maus-Tec's own firmware from that version on, and on the community firmware.

## Plugins

### Drivers (`drivers/`)

A driver is a plugin that controls a piece of hardware. The folder says what a plugin is for; the
plugin's `@type` says how the firmware runs it.

#### Bluetooth toys

A driver connects to a toy found with the device's Bluetooth scan and follows the device's motor
speed.

| Plugin | Device | Firmware | From | Download |
|---|---|---|---|---|
| [lovense](drivers/lovense) | Lovense toys with one vibration motor | 2.0.2+ | Maus-Tec | [lovense-driver.json](https://github.com/Xboarder56/eom3k-community-plugins/releases/download/plugins-latest/lovense-driver.json) |
| [lovense-edge](drivers/lovense-edge) | Lovense Edge and Edge 2 (two motors). **Firmware older than 2.1.3: it may keep running after STOP. Switch the toy off to stop it** | 2.0.2+ | Maus-Tec | [lovense-edge-driver.json](https://github.com/Xboarder56/eom3k-community-plugins/releases/download/plugins-latest/lovense-edge-driver.json) |
| [lovense-max](drivers/lovense-max) | Lovense Max and Max 2 (vibration and air). **Firmware older than 2.1.3: it may keep running after STOP. Switch the toy off to stop it** | 2.0.2+ | Maus-Tec | [lovense-max-driver.json](https://github.com/Xboarder56/eom3k-community-plugins/releases/download/plugins-latest/lovense-max-driver.json) |
| [lovense-nora](drivers/lovense-nora) | Lovense Nora (vibration and rotation). **Firmware older than 2.1.3: it may keep running after STOP. Switch the toy off to stop it** | 2.0.2+ | Maus-Tec | [lovense-nora-driver.json](https://github.com/Xboarder56/eom3k-community-plugins/releases/download/plugins-latest/lovense-nora-driver.json) |
| [nobra](drivers/nobra) | Nobra vibrators | 2.0.2+ | Maus-Tec | [nobra-driver.json](https://github.com/Xboarder56/eom3k-community-plugins/releases/download/plugins-latest/nobra-driver.json) |
| [coyote](drivers/coyote) | DG-Lab Coyote 3.0 e-stim: patterns that follow the motor, shocks on denial that can grow with every edge, each channel by itself. Unofficial. *Experimental*: not yet tried on a real unit, read its README first | [Community 2.1.3+](https://github.com/Xboarder56/eom3k-community-firmware/releases/latest) | Community | [coyote-driver.json](https://github.com/Xboarder56/eom3k-community-plugins/releases/download/plugins-latest/coyote-driver.json) |
| [m1k](drivers/m1k) | Maus-Tec Mercury 1000 (M1K), the same commands as the Maus-Link cable. *Experimental*: read its safety notes first | [Community 2.1.0+](https://github.com/Xboarder56/eom3k-community-firmware/releases/latest) | Community | [m1k-driver.json](https://github.com/Xboarder56/eom3k-community-plugins/releases/download/plugins-latest/m1k-driver.json) |
| [we-vibe](drivers/we-vibe) | We-Vibe toys with one, two or three motors, such as Nova, Sync, Chorus, Wand and Melt ([all models](drivers/we-vibe#models)). Unofficial. *Experimental*: not yet tried on a real toy, read its README first | [Community 2.1.3+](https://github.com/Xboarder56/eom3k-community-firmware/releases/latest) | Community | [we-vibe-driver.json](https://github.com/Xboarder56/eom3k-community-plugins/releases/download/plugins-latest/we-vibe-driver.json) |

#### Other hardware

These do not use Bluetooth.

| Plugin | What it controls | Firmware | From | Download |
|---|---|---|---|---|
| [magbound-lock](drivers/magbound-lock) | Edging game and penalties with a MagBound lock timer on its stock firmware, over Wi-Fi | [Community 2.1.3+](https://github.com/Xboarder56/eom3k-community-firmware/releases/latest) | Community | [magbound-lock.json](https://github.com/Xboarder56/eom3k-community-plugins/releases/download/plugins-latest/magbound-lock.json) |
| [opensmarttimer-lock](drivers/opensmarttimer-lock) | Edging game and penalties with a MagBound lock timer running OpenSmartTimer, over Wi-Fi | [Community 2.1.3+](https://github.com/Xboarder56/eom3k-community-firmware/releases/latest) | Community | [opensmarttimer-lock.json](https://github.com/Xboarder56/eom3k-community-plugins/releases/download/plugins-latest/opensmarttimer-lock.json) |
| [seriouskit-pulse](drivers/seriouskit-pulse) | On/off pulses at a set rhythm (20 to 1000 BPM; many valves will not follow the fast ones) for a 12 V solenoid valve on the motor output, for a SeriousKit or any milking machine with such a valve; in manual mode the speed sets the rhythm. Unofficial, not connected with SeriousKit. **Little tested**: automatic mode on one machine, manual mode not yet. Read its README first | [Community 2.1.3+](https://github.com/Xboarder56/eom3k-community-firmware/releases/latest) | Community | [seriouskit-pulse.json](https://github.com/Xboarder56/eom3k-community-plugins/releases/download/plugins-latest/seriouskit-pulse.json) |

### Features (`features/`)

| Plugin | What it does | Firmware | From | Download |
|---|---|---|---|---|
| [sensitivity-per-denial](features/sensitivity-per-denial) | Each denial lowers the arousal limit a little for the rest of the session, so later edges stop sooner | [Community 2.1.0+](https://github.com/Xboarder56/eom3k-community-firmware/releases/latest) | Community | [sensitivity-per-denial.json](https://github.com/Xboarder56/eom3k-community-plugins/releases/download/plugins-latest/sensitivity-per-denial.json) |
| [dynamic-round-limits](features/dynamic-round-limits) | After a short round, a long rest with the motor off and a lower top speed for the next rounds. *Experimental*: checked on a computer only | [Community 2.1.3+](https://github.com/Xboarder56/eom3k-community-firmware/releases/latest) | Community | [dynamic-round-limits.json](https://github.com/Xboarder56/eom3k-community-plugins/releases/download/plugins-latest/dynamic-round-limits.json) |
| [edge-goal](features/edge-goal) | A session with a goal: after a number of edges or minutes (with a hidden extra) it ends in a way drawn by chance and partly earned with long rounds: stop, release, ruin, or a release that keeps going. The last three run the motor past the limit: read its README first. *Experimental*: checked on a computer only | [Community 2.1.3+](https://github.com/Xboarder56/eom3k-community-firmware/releases/latest) | Community | [edge-goal.json](https://github.com/Xboarder56/eom3k-community-plugins/releases/download/plugins-latest/edge-goal.json) |
| [post-orgasm-torture](features/post-orgasm-torture) | Timed edging session, with a hidden extra time if you like, that permits orgasm, then keeps going for a set time, steadily or in waves. Runs the motor at Motor Max Speed with no stop at the limit: read its README first | [Community 2.1.3+](https://github.com/Xboarder56/eom3k-community-firmware/releases/latest) | Maus-Tec | [post-orgasm-torture.json](https://github.com/Xboarder56/eom3k-community-plugins/releases/download/plugins-latest/post-orgasm-torture.json) |
| [woah-there-buddy](features/woah-there-buddy) | Speed-based alert (example plugin) | 2.1 | Maus-Tec | [woah-there-buddy.json](https://github.com/Xboarder56/eom3k-community-plugins/releases/download/plugins-latest/woah-there-buddy.json) |

Test and example plugins (not for normal use): `hello-world`, `brainfuck` (runtime stress test) and
`hw-api-smoke-test` (drives the motor, LEDs and lock on its own).

## Installing a plugin

**[Community firmware](https://github.com/Xboarder56/eom3k-community-firmware/releases/latest) 2.1.3 or newer: from the device's web page.** Open **Plugins** and tap **Show** at
**Browse plugins**. Your browser gets the list from this repository's site on GitHub (the device itself does
not go online), shows for each plugin what it needs and what to know before installing it, and puts
the one you pick on the device. A plugin that needs newer firmware than yours is not offered.

Later versions: **Update** or **Update all** at the same place, or **Update > Update Plugins** on the
device itself. A plugin that was installed before 2.1.3 and comes with a warning is updated on the web page
the first time, which shows the warning.

**With a file.** Download the plugin's `.json` from the **Download** column above. Those files are rebuilt from
`main` on every change and kept in the
[Latest plugin downloads](https://github.com/Xboarder56/eom3k-community-plugins/releases/tag/plugins-latest)
release. They are the compiled plugins with the spacing taken out, so they install as they are.
Do not use the `plugin.mtp` source: the device only runs the compiled file.

- **Community firmware 2.1.1 or newer:** open the device's web page, go to **Plugins**, then
  **Install a file** (**Install** before 2.1.3), and pick the downloaded file. The device loads it without a restart where
  it can. Each plugin's settings are on the same page (2.1.3).
- **Any firmware, from the SD card:** create `plugins/<plugin-name>/` at the top level of the
  card, put the file in it renamed to `plugin.json`, and restart the device. `<plugin-name>` is
  the file's name without `.json` (for example `plugins/magbound-lock/plugin.json`).

To build them yourself instead, see [Building](#building).

Feature plugins and the drivers for other hardware that drive an output ship turned off: turn
them on in the plugin's settings (Plugin Settings on the device, or the web page). A Bluetooth
driver works once its toy is paired and connected.

## Building

Plugins are written in MTP, Maus-Tec's plugin language, and compiled with
[mt-sdk](https://github.com/MausTec/mt-sdk). The `.mtp` file is the source. `dist/plugin.json` is
the compiled output, so it is never committed: CI rejects a change that commits one.

```sh
npm i -g @maustec/mt-sdk@$(cat .mt-sdk-version)   # the version CI uses

mt-sdk build     # compile every plugin to <plugin>/dist/plugin.json
mt-sdk test      # run every tests/*.test.mtp
mt-sdk package   # dist/packages/<name>-<version>.zip and .sha256
python3 tools/compact_plugins.py   # dist/install/<name>.json, the ready-to-install files
python3 tools/plugin_index.py build   # dist/site, the list the device's web page shows (a new folder)
```

`mt-sdk build` writes the JSON with spacing, which can be more than twice the size; the web
page takes files up to 48 KB. `tools/compact_plugins.py` writes the same plugins without the
spacing, which is what the Download links serve. CI checks that every plugin fits.

## Writing a plugin

**[EVENTS.md](EVENTS.md) lists every event a plugin can use,** with examples, and shows
what Maus-Tec's firmware has, what the community firmware adds, and from which version. The functions are in the firmware's
[plugin API doc](https://github.com/Xboarder56/eom3k-community-firmware/blob/main/doc/PluginHostAPI.md).

Before you change a plugin, read [AGENTS.md](AGENTS.md): the rules that are easy to break, and what a push publishes.

- Start from a plugin of the same kind: [coyote](drivers/coyote) for a Bluetooth driver, or
  [sensitivity-per-denial](features/sensitivity-per-denial) for a feature. Put a plugin that
  controls a piece of hardware under `drivers/`, and one that only changes behaviour under
  `features/`.
- `@platforms` says which firmware a plugin runs on. Plugins that use functions added by the
  community firmware point at a manifest in [`api/`](api) (for example
  `file:../../api/eom3k-2.1.0-rc.7.json`; the newest is `eom3k-2.1.3.json`); the firmware's
  [plugin API doc](https://github.com/Xboarder56/eom3k-community-firmware/blob/main/doc/PluginHostAPI.md)
  describes those functions, and lists the traps of the plugin language.
- Put tests under the plugin's `tests/` folder and keep them passing. Every push and pull request
  runs `mt-sdk build` and `mt-sdk test`.
- Default to off, and stop every output the plugin started when it is turned off, unloaded or
  disconnected.
- [`tools/ble_emulator`](tools/ble_emulator) emulates Bluetooth toys on a Mac, so a device can
  connect to it while you watch the traffic.

- If the plugin needs the community firmware, start its README with the same note as
  [dynamic-round-limits](features/dynamic-round-limits), with the link to the firmware, and link it in the
  Firmware column above.
- Add a `listing.json` next to `plugin.mtp` (see below): without one CI fails.

### Getting it into the list

The list on the device's web page, and the one its own Update Plugins reads, are made by CI from the built plugins on every push to `main`
([`tools/plugin_index.py`](tools/plugin_index.py)): nobody edits them. Once your pull request is merged,
your plugin is in it a few minutes later. What it shows comes from your plugin:

- **Name, version, description, author, permissions:** from the `@` lines of `plugin.mtp`. Raise
  `@version` with every change: the page offers an update only when the version is higher.
- **The group:** a `ble_driver` is under Bluetooth toys, any other plugin in `drivers/` under Other
  hardware, one in `features/` under Features.
- **The oldest firmware it runs on:** what `@platforms` says, or newer if the compiled plugin uses a
  function or an event that came later (compared with the manifests in [`api/`](api)). When the
  firmware gets new functions, add its manifest there.
- **A warning, from `listing.json`:** what someone must know before installing it, in one or two
  sentences. Say it here if nobody has tried the plugin with the real hardware.

```json
{
  "list": true,
  "warning": "Untested on real hardware. Read its README first."
}
```

`"warning": ""` if there is nothing to warn of; `"list": false` keeps a test plugin out of the list.
The warning stays with the plugin: the page shows it every time before the plugin is installed or
updated, so "Untested on real hardware" goes away only when you take it out of `listing.json`. An
update with a new warning, or one that asks for more permissions than the installed version, is never
installed by "Update all": it is left for the user to look at.

MTP looks a lot like Elixir: plugins are chains of actions that transform data through pipes.

## Releasing

Releases are cut per plugin. Bump `@version` in its `plugin.mtp`, merge, then push a tag named
`<plugin-name>-v<version>`, where the name is the `name` in its compiled `plugin.json`:

```sh
git tag coyote-driver-v0.1.1
git push origin coyote-driver-v0.1.1
```

The release workflow tests the plugin, checks the tag against its name and version, and attaches
the zip and checksum to a GitHub release.

## The list's address

`https://xboarder56.github.io/eom3k-community-plugins/index.json`, with the plugin files next to it.
The address is built into every firmware that has Browse plugins: renaming this repository, moving
it or turning its GitHub Pages off ends the list on all of them. CI publishes there itself (job "Publish the
plugin list"); it needs Settings > Pages > Source set to "GitHub Actions", once. Only the list and the
files it names go on that site, each checked against its size, CRC-32 and SHA-256 first.

`index.json` has `format` (1) and `plugins`, each with `name`, `title`, `version`, `group`,
`description`, `author`, `warning`, `warning_id` (its CRC-32, also in the file), `firmware` (the oldest it runs on), `permissions`, `size`, `crc32`
(as `pluginInstall` takes it), `sha256`, `file` (next to the list) and `path` (the folder in this
repository). A change that an older firmware's page could not read needs a new `format`.

**Memory (optional).** An entry may also have `memory`, in bytes: what the plugin holds while it is loaded.
`data` is ordinary memory, the kind that "Free heap" on the device's web page counts. `code` is its compiled
code, which goes to memory that nothing else can use; there are about 25 KB of that for all plugins together, and
what no longer fits takes ordinary memory. CI measures both: `tools/plugin_memory/` loads the finished files with
the firmware's own loader, as a 32-bit program that counts blocks as the device does. It gives up to 0.3 KB less
than the firmware itself. A Bluetooth toy's driver is counted with one toy connected. Loading a plugin takes more for a moment, and so does a web request it makes. A list
without `memory` is just as valid (another repository's, or one made without the program: `python3
tools/plugin_index.py build` with no second argument); the web page then shows nothing about it.

`device.txt`, next to it, says the same in a few bytes for the device itself (Update > Update Plugins
on its screen, firmware 2.1.3 and later). `tools/plugin_index.py` writes both; its first lines describe the
format.

## License

MIT, see [LICENSE](LICENSE) (© Maus-Tec LLC). Community plugins are under the same licence, ©
their authors.
