# Events a plugin can use

A plugin acts when the device tells it something: `on :speed_change with speed do ... end`. This page lists
every event and says who gets it. The details, and the functions a plugin can call, are in the firmware's
[plugin API doc](https://github.com/Xboarder56/eom3k-community-firmware/blob/main/doc/PluginHostAPI.md).
[`api/eom3k-2.1.3.json`](api/eom3k-2.1.3.json) has all functions and events in a form a program can read.

**I want to ...**

| To | Use |
|---|---|
| follow the motor's speed | `speed_change` |
| let the user turn the knob while my plugin runs the motor | [`knob_turn`](#the-knob) |
| do something at each edge | `orgasm_denial` |
| begin something when the user starts a session | `session_start`, not `mode_set` 1 |
| know when the motor starts again after a pause | `round_start` |
| stop what I started | `mode_set` 0, and `disconnect` in a toy's driver |
| do something after a while | `tick`, never `delay` ([why](#waiting)) |

## All events

**Feature** is a plugin of the type `feature`, **Toy** a `ble_driver`. "Since" is empty for what firmware 2.1.0 has
already. A plugin with a handler for an event that its firmware does not know loads all the same: the event
just never comes.

### The session and the motor

| Event | Argument | When | Feature | Toy | Since |
|---|---|---|---|---|---|
| `session_start` | 0 the device's AUTO button, 1 the web page, an app or a phone | A person starts automatic mode. Not when a plugin starts it | yes | yes | 2.1.3 |
| `mode_set` | 0 manual, 1 automatic, 2 a plugin has the motor | The mode is set, also to the same one again. Every STOP sends 0 | yes | since 2.1.3 | |
| `user_stop` | always 0 | A user's stop ended a running session. Comes with `mode_set` 0 | yes | yes | 2.1.3 |
| `round_start` | 0 the first round, 1 after a pause | Automatic mode has started the motor | yes | yes | 2.1.3 |
| `speed_change` | speed, 0 to 255 | The motor's speed changes. Since 2.1.3 also with 0 at every stop, and once after `connect` in a toy's driver | yes | yes | |
| `knob_turn` | steps: above 0 clockwise, below 0 the other way | The knob is turned while a plugin has the motor | yes | no | 2.1.3 |
| `tick` | milliseconds since the start | All the time, many times a second | yes | yes | |

### Arousal (permission `arousal:read`)

| Event | Argument | When | Feature | Toy | Since |
|---|---|---|---|---|---|
| `arousal_change` | arousal | It changes. It can also come with the same value again | yes | yes | |
| `orgasm_denial` | arousal | An edge: the limit was reached and the motor stops | yes | yes | |
| `orgasm_permit` | arousal | The limit was reached and the vibration mode goes on | yes | yes | |
| `edge_start` | arousal | Orgasm detection follows a long squeeze. **Not an edge:** that is `orgasm_denial` | yes | yes | |
| `orgasm_start` | arousal | Orgasm detection reports an orgasm. It can be wrong | yes | yes | |

### The device

| Event | Argument | When | Feature | Toy | Since |
|---|---|---|---|---|---|
| `lock_changed` | 1 locked, 0 unlocked | The controls are locked or unlocked | yes | no | |
| `config_changed` | none | The device's settings were saved | yes | no | |
| `sensor_fault` | 1 stopped, 0 the readings are back | The pressure sensor gave no reading and the motor was stopped | yes | no | 2.1.3 |
| `http_response` | HTTP status | This plugin's web request is finished. Permission `net:http` | yes | yes | |
| `remote_...` | a number | A WebSocket client calls it ([how](https://github.com/Xboarder56/eom3k-community-firmware/blob/main/doc/PluginHostAPI.md#remote-events-remote_-handlers)) | yes | no | |

### Bluetooth, for a toy's driver only

| Event | Argument | When | Permission |
|---|---|---|---|
| `connect`, `disconnect` | none | The toy connects, or its link is gone | none |
| `ble_read` | bytes read, below 0 an error | A `ble_read` is finished | `ble:read` |
| `ble_notify` | bytes received | The toy sent something | `ble:notify` |
| `ble_subscribed` | 0, below 0 an error | A `ble_subscribe` is finished | `ble:notify` |
| `ble_secured` | 0, below 0 an error | A `ble_secure` is finished | `ble:secure` |
| `ble_mtu` | the size | A `ble_request_mtu` is finished | `ble:write` |

## The knob

In manual mode the knob sets the speed, and in automatic mode the Arousal Limit: a plugin does not hear of it.
**While a plugin has the motor, the knob is the plugin's** (firmware 2.1.3 and newer; in older firmware it does
nothing then). It needs the permission `motor:write`:

```elixir
globals do
  int have_motor = 0   # set it to 1 after request_motor_control
  int speed      = 0
end

on :knob_turn with steps do
  # Every feature plugin gets this event, also when another one has the motor.
  return 0 if $have_motor == 0

  $speed = $speed + steps
  $speed = 0 if $speed < 0
  $speed = 255 if $speed > 255
  set_motor_speed $speed
end

on :mode_set with mode do
  # Every STOP comes here with 0: from then on the knob is not ours.
  $have_motor = 0 if mode != 2
end
```

- Turned down to nothing, the motor is off. Never let a turn start a motor that something else has stopped.
- It does not come while the controls are locked, or a menu or a message is open, also a message of your own
  (`notify`).
- A **click** of the knob does not come to plugins. It opens the menu, or marks the recording (Knob Marks).
- A complete example is [seriouskit-pulse](drivers/seriouskit-pulse/plugin.mtp): the knob sets the rhythm.

The other way: leave the motor to automatic mode, and the knob works as always. A plugin can still lower the limit
for the session, or the speed.

## Two commands to a toy

`Vibrate:10;` and then `Air:Level:2;` in one handler: firmware 2.1.3 sends both. **Older firmware keeps one waiting
command for each toy, so the second takes the place of the first,** and after a STOP the toy can keep running. If your
plugin has to run on older firmware, send the second one from a later `tick`. A short `delay` between them
helps too, but holds up the device (below). The rules are in the
[plugin API doc](https://github.com/Xboarder56/eom3k-community-firmware/blob/main/doc/PluginHostAPI.md#bluetooth-ble_driver-plugins).

## Waiting

**`delay` stops the whole device, not only your plugin:** no look at the arousal, no buttons. Since 2.1.3 one call waits
100 ms at most. To do something later, keep the time it began and look at it in `tick`:

```elixir
globals do
  int waiting = 0
  int start_ms = 0
end

on :orgasm_denial do
  $waiting = 1
  $start_ms = millis()
end

on :tick with now do
  return 0 if $waiting == 0 or now - $start_ms < 5000
  $waiting = 0
  log "five seconds after the edge"
end
```

Keep the start, as here, and not the end (`millis() + 5000`): after some hours that sum is no longer exact, and the end
may never come. This and the other
[traps of the plugin language](https://github.com/Xboarder56/eom3k-community-firmware/blob/main/doc/PluginHostAPI.md#traps-in-the-plugin-language)
give no error: read them once.

Before you publish a plugin, read [AGENTS.md](AGENTS.md): what to stop and when, and how plugins get along with each
other.
