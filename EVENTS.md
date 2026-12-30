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

**Stock** is Maus-Tec's own firmware (2.0.2 to 2.1.0-rc.1, its newest), and **Community** is
[this project's](https://github.com/Xboarder56/eom3k-community-firmware). **Feature** is a plugin of the type
`feature`, **Toy** a `ble_driver`.

- **yes** means every version, **no** means never, and a number is the first version that has it. The
  newest community firmware is on its [release page](https://github.com/Xboarder56/eom3k-community-firmware/releases/latest).
- A plugin with a handler for an event that its firmware does not know loads all the same: the event just never comes.

### The session and the motor

| Event | Argument | When | Stock | Community, Feature | Community, Toy |
|---|---|---|---|---|---|
| `session_start` | 0 the device's AUTO button, 1 the web page, an app or a phone | A person starts automatic mode. Not when a plugin starts it | no | 2.1.3 | 2.1.3 |
| `mode_set` | 0 manual, 1 automatic, 2 a plugin has the motor | The mode is set, also to the same one again. Every STOP sends 0 | Feature only | yes | 2.1.3 |
| `user_stop` | always 0 | A user's stop ended a running session. Comes with `mode_set` 0 | no | 2.1.3 | 2.1.3 |
| `round_start` | 0 the first round, 1 after a pause | Automatic mode has started the motor | no | 2.1.3 | 2.1.3 |
| `speed_change` | speed, 0 to 255 | The motor's speed changes | yes | yes | yes |
| `knob_turn` | steps: above 0 clockwise, below 0 the other way | The knob is turned while a plugin has the motor | no | 2.1.3 | no |
| `tick` | milliseconds since the start | All the time, many times a second | Toy; Feature from 2.1.0-rc.1 | yes | yes |

### Arousal (permission `arousal:read`)

| Event | Argument | When | Stock | Community, Feature | Community, Toy |
|---|---|---|---|---|---|
| `arousal_change` | arousal | It changes. It can also come with the same value again | yes | yes | yes |
| `orgasm_denial` | arousal | An edge: the limit was reached and the motor stops | Feature only | yes | 2.1.0 |
| `orgasm_permit` | arousal | The limit was reached and the vibration mode goes on | Feature only | yes | 2.1.0 |
| `orgasm_start` | arousal | Orgasm detection reports an orgasm. It can be wrong | Feature only | yes | 2.1.0 |
| `edge_start` | arousal | Orgasm detection follows a long squeeze. **Not an edge:** that is `orgasm_denial` | never sent | 2.1.0 | 2.1.0 |

### The device

| Event | Argument | When | Stock | Community, Feature | Community, Toy |
|---|---|---|---|---|---|
| `lock_changed` | 1 locked, 0 unlocked | The controls are locked or unlocked | no | 2.1.0 | no |
| `config_changed` | none | The device's settings were saved | no | 2.1.0 | no |
| `sensor_fault` | 1 stopped, 0 the readings are back | The pressure sensor gave no reading and the motor was stopped | no | 2.1.3 | no |
| `http_response` | HTTP status | This plugin's web request is finished. Permission `net:http` | no | 2.1.0 | 2.1.0 |
| `remote_...` | a number | A WebSocket client calls it ([how](https://github.com/Xboarder56/eom3k-community-firmware/blob/main/doc/PluginHostAPI.md#remote-events-remote_-handlers)) | no | 2.1.0 | no |

### Bluetooth, for a toy's driver only

| Event | Argument | When | Permission | Stock | Community |
|---|---|---|---|---|---|
| `connect`, `disconnect` | none | The toy connects, or its link is gone | none | yes | yes |
| `ble_read` | bytes read, below 0 an error | A `ble_read` is finished | `ble:read` | no | 2.1.0 |
| `ble_notify` | bytes received | The toy sent something | `ble:notify` | no | 2.1.0 |
| `ble_subscribed` | 0, below 0 an error | A `ble_subscribe` is finished | `ble:notify` | no | 2.1.0 |
| `ble_secured` | 0, below 0 an error | A `ble_secure` is finished | `ble:secure` | no | 2.1.0 |
| `ble_mtu` | the size | A `ble_request_mtu` is finished | `ble:write` | no | 2.1.0 |

### The same, but it behaves differently

| What | Stock | Community |
|---|---|---|
| The argument of `orgasm_denial`, `orgasm_permit` and `orgasm_start` | always 0 | the arousal, from 2.1.0 |
| `speed_change` 0 again when the speed is 0 already, so that a toy that missed one stops | with the device's STOP button | with every stop, from 2.1.3 |
| A toy's driver after `connect` | waits for the next change of speed | gets the present speed once, from 2.1.3 |
| [Two commands to a toy](#two-commands-to-a-toy) in one handler | the second mostly takes the place of the first | both go out, from 2.1.3 |
| [`delay`](#waiting) | as long as you say | 100 ms at most, from 2.1.3 |
| Who can set the motor's speed in plugin mode | every plugin (stock has this mode from 2.1.0-rc.1) | only the one that took the motor, from 2.1.3 |
| A speed or a stop from an app (WebSocket `setMotor`) | no `speed_change`: a toy keeps its speed | `speed_change`, from 2.1.0 |

## The knob

In manual mode the knob sets the speed, and in automatic mode the Arousal Limit: a plugin does not hear of it.
**While a plugin has the motor, the knob is the plugin's** (community firmware 2.1.3 and newer; in stock and in
older versions it does nothing then). It needs the permission `motor:write`:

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

`Vibrate:10;` and then `Air:Level:2;` in one handler: community firmware 2.1.3 sends both. **Stock and older
versions keep one waiting command for each toy, so the second takes the place of the first,** and after
a STOP the toy can keep running. If your plugin has to run there too, send the second one from a later `tick`. A
short `delay` between them helps too, but holds up the device (below). The rules are in the
[plugin API doc](https://github.com/Xboarder56/eom3k-community-firmware/blob/main/doc/PluginHostAPI.md#bluetooth-ble_driver-plugins).

## Waiting

**`delay` stops the whole device, not only your plugin:** no look at the arousal, no buttons. From community
firmware 2.1.3 on, one call waits 100 ms at most. To do something later, keep the time it began and look at it in `tick`:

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
