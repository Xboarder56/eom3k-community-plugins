# Lovense Nora Driver

BLE driver for the Lovense **Nora**: a dual-actuator toy with an internal vibration motor
and an externally rotating arm.

Matches devices advertising with the `LVS-Nora` name prefix (e.g. `LVS-Nora36`).

> **On firmware older than 2.1.3 the toy may keep running after STOP** (and after a denial): the
> device can lose the stop of the vibration motor, and pressing STOP again does not
> send it again. Switch the toy off to stop it. Firmware 2.1.3 fixes this for this plugin as it is.

> **Note:** Do not install this alongside the generic `lovense` driver. Both match on the
> `LVS-` prefix and one will silently claim the device first.

## Actuators

| Actuator | Protocol command | Config option |
|----------|------------------|---------------|
| Internal vibration motor | `Vibrate:N;` | `max_vibrate` |
| Rotating external arm | `Rotate:N;` | `max_rotate` |

Setting `max_rotate` to `0` fully disables rotation commands so the arm stays still (or
at whatever speed was last set by the hardware button on the device).

Rotation direction is not managed by this driver.

## Configuration

| Option | Range | Default | Description |
|--------|-------|---------|-------------|
| `max_vibrate` | 1–20 | 20 | Maximum vibration speed |
| `max_rotate` | 0–20 | 12 | Maximum rotation speed; `0` disables rotation commands |

Both levels scale linearly with the EOM motor speed (0–255 maps to 0–max).

## Installation

See [Installing a plugin](../../README.md#installing-a-plugin). Then turn on Networking > Enable
Bluetooth on the device, and pair the toy from Networking > Scan for Devices.

## License

MIT — see [LICENSE](../../LICENSE)
