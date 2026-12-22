# Hello World

Test fixture plugin. Each time a mode is set (`mode_set`) it reads `runCount` from plugin config, increments it,
saves it back, and logs the result along with the current `wifi_on` system config value.

Also logs incoming `speed_change` events, which is useful for confirming event dispatch
without BLE hardware.

Not intended for production use: it saves its settings to the SD card at every mode change.

It is written for the plugin format of firmware 2.1. Version 1.0.0 was not: it showed an error at
every speed change.

## What to verify

- Serial log shows `hello-world: run #N` each time a mode is set, for example with AUTO or STOP
  (N increments, and goes on after a restart)
- `wifi_on` value in log matches device settings
- Speed changes produce log lines when the device is in an active session

## Installation

Copy `plugin.json` to `plugins/hello-world/` on your SD card and restart.

## License

MIT — see [LICENSE](../../LICENSE)
