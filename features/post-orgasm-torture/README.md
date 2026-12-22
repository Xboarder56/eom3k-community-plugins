# Post-Orgasm Torture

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
  Detection Armed in the Orgasm Detection settings. If none is detected, the motor stays at
  Motor Max Speed until Max Finish Time is over, and then stops.

## A session

1. **Edging.** Turn the plugin on in its settings and start automatic mode. The device edges as
   usual for Auto-Edging Duration. The plugin does nothing yet.
2. **Finish.** The knob light turns green, "orgasm permitted" shows, and the motor goes to
   Motor Max Speed until an orgasm is detected, for Max Finish Time at most. When that is over the motor
   stops, the controls are unlocked and "time's up, motor stopped" shows.
3. **After the orgasm.** The knob light turns red and the motor stays at Motor Max Speed for
   Post-Orgasm Duration. Then it slows to 0, the controls are unlocked, and the device is in manual mode.

You can end it at any time with STOP (unless the controls are locked, see above), by switching to
manual, or by turning the plugin off. Each ends the session and unlocks what the plugin locked.
Starting automatic mode in the second or third phase ends the session and starts a new one, from
the edging phase.

**Motor Max Speed** is the device's own setting (Edging Settings). If you change it during a session, on
the web page for example, the motor follows within half a second, up or down; while it slows down at
the end, only down. If the plugin cannot read the setting when edging is over, there is no finish
phase: it says so, and the device goes on edging as usual. If a later reading fails, it keeps the
last speed.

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

## Firmware

It needs firmware 2.1.

To read Motor Max Speed it asks for the permission `syscfg:read`. That covers all the device's
settings, the Wi-Fi password included; there is no narrower one. The plugin reads only
`motor_max_speed`, and it has no network access.

## Changes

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
