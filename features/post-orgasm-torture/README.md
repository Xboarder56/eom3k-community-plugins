# Post-Orgasm Torture

> **Needs the EOM3000 community firmware 2.1.3 or newer.**
> [Download it and see how to install it](https://github.com/Xboarder56/eom3k-community-firmware/releases/latest).
> Update the device first, then install the plugin. It is not made for Maus-Tec's own firmware.

A timed edging session in three phases. The device edges you automatically, then the plugin lets
you finish, and then it keeps going for a set time.

## Read this first

- **It runs the motor at your Motor Max Speed for minutes, with no stop at the Arousal Limit.** Set
  Motor Max Speed to what you can take for that long, and try it with nothing attached first.
- **The lock settings switch off the device's own STOP button.** While the controls are locked, all
  buttons and the knob are ignored, STOP included. What still works:
  - hold the left and right buttons (BACK and OK) together for 5 seconds: this unlocks, then press
    STOP;
  - STOP on the device's web page or in an app;
  - switching the device off.

  Leave both lock settings off until you know how a session goes.
- **It needs orgasm detection.** The third phase starts when the device detects an orgasm, so turn on
  Detection Armed in the Orgasm Detection settings. If it is off, the plugin says so when a session
  starts. If no orgasm is detected, the motor stays at Motor Max Speed until Max Finish Time is over,
  and then stops.
- **Switching to manual ends the session, but the motor runs on** at the speed it has, without a limit,
  as always on this device. To stop it, press STOP.
- **New in 0.4.0 and tried on a computer only, not yet on a real device:** the hidden extra time, the
  ramp up and the wave.

## A session

1. **Edging.** Turn the plugin on in its settings and start automatic mode. The device edges as usual
   for Auto-Edging Duration. With Random Extra Time above 0, a hidden time between 0 and that is
   added, drawn anew for each session, so you do not know when the next phase comes. The plugin does
   nothing yet.
2. **Finish.** The knob light turns green, "orgasm permitted" shows, and the motor goes up to Motor
   Max Speed, from the speed it has at that moment, within the Ramp-Up time. It stays there until an
   orgasm is detected, for Max Finish Time at most. When that is over the motor stops, the controls
   are unlocked and "time's up, motor stopped" shows. The Ramp-Up is part of Max Finish Time.
3. **After the orgasm.** The knob light turns red and the motor stays at Motor Max Speed for
   Post-Orgasm Duration, or, with Wave Low below 100, swings between Wave Low and Motor Max Speed. (An
   orgasm during the Ramp-Up does not cut it short: the speed goes on rising.) Then it slows to 0, the
   controls are unlocked, and the device is in manual mode.

You can end it at any time with STOP (unless the controls are locked, see above), by switching to
manual (the motor then runs on, see above), or by turning the plugin off. Each ends the session and
unlocks what the plugin locked. Automatic mode chosen in
the second or third phase, on the web page for example, ends the session too: the device then edges
as usual, with its limit, until you stop it. For a new timed session press STOP, then AUTO.

**Motor Max Speed** is the device's own setting (Edging Settings). If you change it during a session,
on the web page for example, the motor follows within half a second, up or down; while it slows down
at the end, only down. The plugin never sets a higher speed, and it changes no setting of the device.
If the plugin cannot read the setting when edging is over, there is no finish phase: it says so, and
the device goes on edging as usual. If a later reading fails, it keeps the last speed.

## With other plugins

- **A session starts only when automatic mode comes after manual mode.** Another plugin that starts
  automatic mode again after a rest of its own (Dynamic Round Limits) does not start a session, and
  does not set back the edging time or draw a new hidden time. Turned on in the middle of a session,
  the plugin waits for the next one.
- While another plugin has the motor, for its rest or its finish phase, phase 2 waits until automatic mode
  is back.
- If another plugin takes the motor in phase 2 or 3, this one lets go, unlocks what it locked and
  starts nothing. If that plugin then starts automatic mode, the device goes on edging until you stop it.
- At its own end it looks that the device is in manual mode, and stops the motor again if not, 5 times
  more at most.
- It goes with Dynamic Round Limits, Sensitivity Per Denial and the two lock plugins. With a lock's
  game, whichever ends first ends the session: a lock with Unlock After Orgasm that reaches its goal
  while you are edging runs its own finish phase, and there is no phase 2; and the end of phase 2 or 3
  ends a lock's game that is still running, which opens the lock.
- Do not use it with Edge Goal or another plugin that runs the motor after a goal, nor with SeriousKit
  Pulse.

## Settings (`Menu → Plugin Settings → Post-Orgasm Torture`)

| Setting | Range / Default | Description |
| --- | --- | --- |
| **Enable Post-Orgasm Torture** (`enabled`) | `ON`/`OFF` (`OFF`) | With it on, every automatic session is a timed one |
| **Auto-Edging Duration (min)** (`auto_edging_minutes`) | `1–300` (`30`) | How long the device edges before you may finish |
| **Max Finish Time (min)** (`max_finish_minutes`) | `1–60` (`10`) | The longest time at Motor Max Speed while waiting for an orgasm |
| **Post-Orgasm Duration (sec)** (`post_orgasm_seconds`) | `1–300` (`10`) | How long the motor stays at Motor Max Speed after the orgasm |
| **Ramp-Down Step per Tick** (`ramp_down_step`) | `1–255` (`5`) | How fast it slows down at the end: `5` takes about two seconds from 255, `255` stops at once |
| **Lock Controls During Permit-Orgasm** (`lock_during_permit`) | `ON`/`OFF` (`OFF`) | Locks the controls from the start of phase 2 until the session ends |
| **Lock Controls During Post-Orgasm** (`lock_during_post_orgasm`) | `ON`/`OFF` (`OFF`) | Locks the controls from the orgasm until the session ends |
| **Random Extra Time (min)** (`random_extra_minutes`) | `0–180` (`0`) | A hidden time from 0 to this is added to Auto-Edging Duration. `0`: none |
| **Ramp-Up (sec)** (`ramp_up_seconds`) | `0–60` (`3`) | How long the motor takes to reach Motor Max Speed when you may finish. `0`: at once |
| **Wave Low (%)** (`wave_low_pct`) | `10–100` (`100`) | After the orgasm the speed swings between this share of Motor Max Speed and all of it. `100`: steady |
| **Wave Period (sec)** (`wave_period_seconds`) | `1–30` (`2`) | How long one swing down and up again takes |

A low Wave Low can be too little for your motor to turn at all; it then stands still for part of each swing.
With Random Extra Time 0, Ramp-Up 0 and Wave Low 100 the motor runs as with version 0.3.0.

## Firmware

It needs the [community firmware](https://github.com/Xboarder56/eom3k-community-firmware/releases/latest) 2.1.3 or newer (0.3.0 needed 2.1). A ramp or a wave sets a new speed many times a second, and
before 2.1.3 one that came at the very moment of a STOP could have started the motor again.

To read Motor Max Speed it asks for the permission `syscfg:read`. That covers all the device's
settings except the Wi-Fi password; there is no narrower one. The plugin reads only
`motor_max_speed` and `od_detection_armed`, and it has no network access.

## Changes

### 0.4.0

- New settings: Random Extra Time, Ramp-Up, Wave Low and Wave Period. Only Ramp-Up is on without your
  doing: the motor now takes 3 seconds to reach Motor Max Speed instead of going there at once.
- It says at the start when Detection Armed is off.
- A saved setting outside its range is held to the range.
- Another plugin that starts automatic mode after a rest no longer starts a new session or a new edging
  time. Automatic mode chosen in phase 2 or 3 no longer starts one either.
- It needs firmware 2.1.3.

### 0.3.0

- It runs at Motor Max Speed instead of always at full speed (255), and follows a change of it.

### 0.2.0

- New setting Max Finish Time. Before, with no orgasm detected, the motor ran at full speed without
  end.
- STOP on the web page unlocks the controls. Before, they stayed locked.
- Automatic mode started in the third phase no longer gives an error at every step.
- Turning the plugin off during a session stops the motor and unlocks.
- At the end the motor is at 0 before it is handed back to the device.
- The plugin only releases a lock of its own, not one from an app.

## License

MIT, see [LICENSE](../../LICENSE)
