# Lovense Max Driver

BLE driver for the Lovense **Max** and **Max 2**: a sleeve-style device combining a
vibration motor with a pneumatic air pump that creates a contracting/stroking sensation.

Matches devices advertising with the `LVS-Max` name prefix (e.g. `LVS-Max20`).

> **On firmware older than 2.1.3 the toy may keep running after STOP** (and after a denial): the
> device can lose a stop, and pressing STOP again does not send it again. Switch the toy off to stop
> it. Version 1.0.0 of this plugin also kept the air pump going after STOP, on any firmware: update
> the plugin.

> **Note:** Do not install this alongside the generic `lovense` driver. Both match on the
> `LVS-` prefix and one will silently claim the device first.

## Actuators

| Actuator | Protocol command | Notes |
|----------|------------------|-------|
| Vibration motor | `Vibrate:N;` (0–20) | Follows EoM speed signal |
| Air pump | `Air:Level:N;` (0–5) | Oscillates between `air_min` and `air_max` while the speed is above 0; at speed 0 it goes to `air_min` and stays there |

## Configuration

| Option | Range | Default | Description |
|--------|-------|---------|-------------|
| `max_level` | 0–20 | 20 | Maximum vibration speed |
| `air_min` | 0–5 | 1 | Air level at the deflated end of each stroke |
| `air_max` | 0–5 | 3 | Air level at the inflated end of each stroke. Lovense's own app interface goes up to 3, notes on the Bluetooth command up to 5: 4 and 5 may do nothing more than 3 |
| `osc_period_ms` | 500–10000 | 2000 | Duration of one full inflate/deflate cycle (ms) |
| `osc_enabled` | bool | true | Disable to stop oscillation (holds at `air_min`) |
| `osc_period_min_ms` | 200–10000 | 400 | Oscillation period at full vibration speed (ms); only used when `osc_speed_linked` is enabled |
| `osc_speed_linked` | bool | true | Scale oscillation speed with the EoM speed signal (`osc_period_ms` at idle → `osc_period_min_ms` at full speed) |

## Installation

See [Installing a plugin](../../README.md#installing-a-plugin). Then turn on Networking > Enable
Bluetooth on the device, and pair the toy from Networking > Scan for Devices.

## License

MIT — see [LICENSE](../../LICENSE)
