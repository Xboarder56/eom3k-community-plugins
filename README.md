# EOM3000 Community Plugins

Plugins and Bluetooth drivers for the Maus-Tec Edge-o-Matic 3000, maintained alongside the
[EOM3000 community firmware](https://github.com/Xboarder56/eom3k-community-firmware).

This is a community fork of [MausTec/eom-plugins](https://github.com/MausTec/eom-plugins). It is
not affiliated with or endorsed by Maus-Tec. Maus-Tec's own plugins are kept here unchanged apart
from fixes, and the community plugins are added next to them. Most plugins also run on Maus-Tec's
firmware 2.1. The "Firmware" column says what each one needs.

> **Safety.** A plugin can start and stop motors and other outputs. Try a new plugin, or a new
> version of one, with nothing attached first, and keep the device's STOP within reach. Plugins
> marked *experimental* have not been tried with the real hardware yet.

## Plugins

### Bluetooth drivers (`drivers/`)

A driver connects to a toy found with the device's Bluetooth scan and follows the device's motor
speed.

| Plugin | Device | Firmware | From |
|---|---|---|---|
| [lovense](drivers/lovense) | Lovense toys with one vibration motor | 2.0.2+ | Maus-Tec |
| [lovense-edge](drivers/lovense-edge) | Lovense Edge and Edge 2 (two motors) | 2.0.2+ | Maus-Tec |
| [lovense-max](drivers/lovense-max) | Lovense Max and Max 2 (vibration and air) | 2.0.2+ | Maus-Tec |
| [lovense-nora](drivers/lovense-nora) | Lovense Nora (vibration and rotation) | 2.0.2+ | Maus-Tec |
| [nobra](drivers/nobra) | Nobra vibrators | 2.0.2+ | Maus-Tec |
| [coyote](drivers/coyote) | DG-Lab Coyote 3.0 e-stim, with patterns and a zap on denial | 2.1.0-rc.4+ | Community |
| [m1k](drivers/m1k) | Maus-Tec Mercury 1000 (M1K), the same commands as the Maus-Link cable. *Experimental*: read its safety notes first | 2.1.0-rc.4+ | Community |

### Features (`features/`)

| Plugin | What it does | Firmware | From |
|---|---|---|---|
| [sensitivity-per-denial](features/sensitivity-per-denial) | Each denial lowers the arousal limit a little for the rest of the session, so later edges stop sooner | 2.1.0-rc.7+ | Community |
| [magbound-lock](features/magbound-lock) | Edging game and penalties with a MagBound lock timer on its stock firmware, over Wi-Fi | 2.1.0-rc.4+ | Community |
| [opensmarttimer-lock](features/opensmarttimer-lock) | Edging game and penalties with a MagBound lock timer running OpenSmartTimer, over Wi-Fi | 2.1.0-rc.4+ | Community |
| [post-orgasm-torture](features/post-orgasm-torture) | Timed edging session that permits orgasm, then keeps going for a set time | 2.1 | Maus-Tec |
| [woah-there-buddy](features/woah-there-buddy) | Speed-based alert (example plugin) | 2.1 | Maus-Tec |

Test and example plugins (not for normal use): `hello-world`, `brainfuck` (runtime stress test) and
`hw-api-smoke-test` (drives the motor, LEDs and lock on its own).

## Installing a plugin

No packaged releases are published from this fork yet, so build the plugin first (see
[Building](#building)). That gives you `<plugin>/dist/plugin.json`. Do not copy the `plugin.mtp`
source: the device only runs the compiled `plugin.json`.

- **Community firmware 2.1.1 or newer:** open the device's web page, go to **Plugins**, then
  **Install a plugin**, and pick the `plugin.json`. The device loads it without a restart where
  it can. Each plugin's settings are on the same page (2.1.3).
- **Any firmware, from the SD card:** create `plugins/<plugin-name>/` at the top level of the
  card, put `plugin.json` in it, and restart the device.

Feature plugins that drive an output ship turned off: turn them on in the plugin's settings
(Plugin Settings on the device, or the web page). A driver works once its toy is paired and
connected.

## Building

Plugins are written in MTP, Maus-Tec's plugin language, and compiled with
[mt-sdk](https://github.com/MausTec/mt-sdk). The `.mtp` file is the source. `dist/plugin.json` is
the compiled output, so it is never committed: CI rejects a change that commits one.

```sh
npm i -g @maustec/mt-sdk@$(cat .mt-sdk-version)   # the version CI uses

mt-sdk build     # compile every plugin to <plugin>/dist/plugin.json
mt-sdk test      # run every tests/*.test.mtp
mt-sdk package   # dist/packages/<name>-<version>.zip and .sha256
```

## Writing a plugin

- Start from a plugin of the same kind: [coyote](drivers/coyote) for a Bluetooth driver, or
  [sensitivity-per-denial](features/sensitivity-per-denial) for a feature.
- `@platforms` says which firmware a plugin runs on. Plugins that use functions added by the
  community firmware point at a manifest in [`api/`](api) (for example
  `file:../../api/eom3k-2.1.0-rc.7.json`); the firmware's
  [plugin API doc](https://github.com/Xboarder56/eom3k-community-firmware/blob/main/doc/PluginHostAPI.md)
  describes those functions.
- Put tests under the plugin's `tests/` folder and keep them passing. Every push and pull request
  runs `mt-sdk build` and `mt-sdk test`.
- Default to off, and stop every output the plugin started when it is turned off, unloaded or
  disconnected.
- [`tools/ble_emulator`](tools/ble_emulator) emulates Bluetooth toys on a Mac, so a device can
  connect to it while you watch the traffic.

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

## License

MIT, see [LICENSE](LICENSE) (© Maus-Tec LLC). Community plugins are under the same licence, ©
their authors.
