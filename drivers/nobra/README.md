# Nobra Driver

BLE driver for Nobra devices. Matches on the exact name `NobraControl` and sends
single-character speed commands (`p` for stop, `a`–`o` for levels 1–15).

The device needs to be in Bluetooth mode (green indicator light) before pairing. If it
isn't, hold both outer buttons on the control box and power-cycle the unit.

Max level is configurable via `max_level` in plugin config (1–15, default 15).

A speed so low that its level rounds to 0 is sent as a stop: up to 8 of 255 with max level 15, up to
42 with max level 3. Version 1.0.0 sent an unknown command there instead.

## Installation

See [Installing a plugin](../../README.md#installing-a-plugin). Then turn on Networking > Enable
Bluetooth on the device, and pair the toy from Networking > Scan for Devices.

## License

MIT — see [LICENSE](../../LICENSE)
