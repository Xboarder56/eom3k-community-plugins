# Breathing Room

Feature plugin for the Edge-o-Matic 3000 on the community firmware (`2.1.0-rc.7+`). When the
rounds of an automatic edging session get short, it takes a long rest after the denial before the
next round starts.

## Why

In an automatic session each round tends to be shorter than the one before: in recorded sessions
each round was about 0.86 times as long as the previous one. A short round means you are getting
close to the edge more quickly, and the next edge comes sooner still.

In the two recorded sessions where this was clearest, the first round under about 100 s came two
rounds before an accidental orgasm, and no round of 97 s or longer ended in one. The normal
cooldown after a denial is only a few seconds. Breathing Room gives you a real break once the
rounds get short.

This is an early pattern from only two sessions. Nobody has measured yet whether a long rest
makes the next rounds longer again. If you try it, watch whether the rounds after a rest grow back
above Short Round.

## What it does

A **round** runs from the moment the motor starts in automatic mode to the denial that ends it.
The motor starts at the beginning of the session, at the end of a normal cooldown, and at the end
of one of this plugin's rests. The cooldown itself is not part of the round.

After each denial in automatic mode:

- **Round shorter than Short Round:** the plugin holds the motor at 0 for **Rest s**. It shows
  `Short round 84 s: resting 60 s`. When the time is up, it waits until arousal is at or below
  **Resume Level %** of your Arousal Limit (`Rest over, waiting for arousal` if it is still higher).
  Then it hands the device back to automatic mode, which starts the vibration mode again from its
  start speed, as after a normal cooldown. The next round starts there.
- **Round of Short Round or longer:** nothing changes. You get the normal cooldown.

**Max Rests** limits how many rests one session gets (`0` = no limit). Everything is counted per
session. A session ends when the device goes back to manual mode.

**Setting Short Round.** A good value is your Ramp Time plus about 15 s. That is 100 s with an
85 s ramp. A round shorter than that means you reached the edge before the ramp could do much. The
plugin cannot read Ramp Time itself: on this firmware, reading a device setting needs access to
all of them, Wi-Fi password included. So it is a setting here.

**The first round** counts like any other: from the moment the motor starts after you press
automatic.

**Turning it on mid-session.** The plugin keeps timing rounds while it is turned off, so the round
that is running counts correctly from its real start. If the plugin was installed or loaded during
a session, it starts with the next automatic session.

## Settings (`Menu → Plugin Settings → Breathing Room`)

| Setting | Range / Default | Description |
| --- | --- | --- |
| **Enable Breathing Room** | `ON`/`OFF` (`OFF`) | Master switch (off by default) |
| **Short Round s** | `30–600` (`100`) | A round shorter than this gets a rest. Ramp Time + 15 s is a good start |
| **Rest s** | `10–300` (`60`) | How long the motor stays off after a short round |
| **Resume Level %** | `5–100` (`50`) | After the rest, wait until arousal is at or below this share of the Arousal Limit |
| **Max Rests (0=no cap)** | `0–50` (`0`) | Most rests per session; `0` means no limit |
| **Show Messages** | `ON`/`OFF` (`ON`) | Show the rest messages on the screen |

## Safety

- **It only ever makes things calmer.** The only motor speed it ever sets is 0. It never runs the
  motor itself; when a rest ends, automatic mode takes over exactly as after a normal cooldown.
- **During a rest the plugin holds the motor.** While a plugin holds the motor, the firmware's
  arousal stop and Motor Max are not applied. That does not matter here, because the motor is
  held at 0. It is the reason this plugin never sets any other speed.
- **STOP always wins.** STOP, the web page's stop, or switching to manual ends the rest and the
  session. The plugin only goes back to automatic while the device is still in its rest. It never
  restarts the motor after a stop.
- **An orgasm during a rest ends the session.** The device goes to manual mode with the motor at
  0 (`Orgasm during the rest: stopped`). The hand-back waits at least a second after the denial,
  so it works the same on firmware before 2.1.3.
- **Turning the plugin off during a rest** returns to automatic mode straight away.
- **The resume-level wait has no time limit.** If arousal stays above Resume Level, the motor stays
  off. Press STOP, switch to manual, or press automatic to go on.
- Resume Level is a share of your saved Arousal Limit. A lower limit from another plugin (for
  example [Sensitivity Per Denial](../sensitivity-per-denial)) is not included.
- Do not combine it with another plugin that takes the motor after a denial (for example
  [Post-Orgasm Torture](../post-orgasm-torture)).
- Off by default. Nothing is saved: every session starts from scratch.
- Times are in whole seconds. If the device's uptime clock wraps around (after about 24 days),
  that round counts as long and a running rest goes straight to the resume-level wait.

## Firmware

Needs the community firmware `2.1.0-rc.7` or newer (`start_automatic_control`). It does not run
on Maus-Tec's firmware.

- **2.1.1 and newer:** the web page's stop also blocks plugins from restarting until you act.
- **2.1.0:** that block is missing. The plugin's own check still stops it from restarting after a
  stop.

Not yet tried on a device.

## Memory

About 9.9 KB of RAM once loaded, and about 14.6 KB at most while it loads. Measured with the host
heap model of the firmware's plugin loader, from the compact install file.

## License

MIT
