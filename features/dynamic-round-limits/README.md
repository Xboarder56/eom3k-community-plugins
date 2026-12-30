# Dynamic Round Limits

> **Needs the EOM3000 community firmware 2.1.3 or newer.**
> [Download it and see how to install it](https://github.com/Xboarder56/eom3k-community-firmware/releases/latest).
> Update the device first, then install the plugin. It is not made for Maus-Tec's own firmware.

Feature plugin for the Edge-o-Matic 3000.
When the rounds of an automatic edging session get short, it takes a long rest after the denial
and lowers the top motor speed for the rounds that follow.

## Why

In an automatic session each round tends to be shorter than the one before: in recorded sessions
each round was about 0.86 times as long as the previous one. A short round means you are getting
close to the edge more quickly, and the next edge comes sooner still.

In the two recorded sessions where this was clearest, the first round under about 100 s came two
rounds before an accidental orgasm, and no round of 97 s or longer ended in one. The normal
cooldown after a denial is only a few seconds. Dynamic Round Limits gives you a real break and a
gentler next round once the rounds get short.

This is an early pattern from only two sessions. Nobody has measured yet whether a long rest or a
lower top speed makes the next rounds longer again. If you try it, watch whether the rounds after
a short one grow back above Short Round.

## What it does

A **round** runs from the moment the motor starts in automatic mode to the denial that ends it.
The motor starts at the beginning of the session, at the end of a normal cooldown, and at the end
of one of this plugin's rests. The cooldown itself is not part of the round.

After each denial in automatic mode, if the round was shorter than **Short Round**:

- **Long Rest** (on by default): the plugin holds the motor at 0 for **Rest s**. When the time is
  up, it waits until arousal is at or below **Resume Level %** of your Arousal Limit
  (`Rest over, waiting for arousal` if it is still higher). Then it hands the device back to
  automatic mode, which starts the vibration mode again from its start speed, as after a normal
  cooldown. The next round starts there.
- **Lower Speed** (on by default): automatic mode's motor speed is turned down by **Speed Step %**
  more for the rest of the session, never below **Lowest Speed %**. With the defaults the rounds
  after the first short one run at 85 %, then 70 %, 55 % and 50 %. The ramp keeps its timing and
  only its top is lower. The device still stops at the arousal limit as usual. The speed is never
  raised again during the session, even after long rounds.

Turn either one off to use only the other. The message shows what was done:
`Short round 84 s: rest 60 s, next round 85 %`.

Rounds of Short Round or longer change nothing: you get the normal cooldown.

**Max Actions** limits how many short rounds one session acts on (`0` = no limit). Everything is
for this session only. A session ends when the device goes back to manual mode or STOP is
pressed. The firmware then puts the speed back to 100 %. It also does so when you turn the plugin
off or remove it.

**Setting Short Round.** A good value is your Ramp Time plus about 15 s. That is 100 s with an
85 s ramp. A round shorter than that means you reached the edge before the ramp could do much. The
plugin cannot read Ramp Time itself: on this firmware, reading a device setting needs access to
all of them, Wi-Fi password included. So it is a setting here.

**The first round** counts like any other: from the moment the motor starts after you press
automatic.

**Turning it on mid-session.** The plugin keeps timing rounds while it is turned off, so the round
that is running counts correctly from its real start. If the plugin was installed or loaded during
a session, it starts with the next automatic session.

## Settings (`Menu → Plugin Settings → Dynamic Round Limits`)

| Setting | Range / Default | Description |
| --- | --- | --- |
| **Enable Round Limits** | `ON`/`OFF` (`OFF`) | Master switch (off by default) |
| **Short Round s** | `30–600` (`100`) | A round shorter than this is acted on. Ramp Time + 15 s is a good start |
| **Long Rest** | `ON`/`OFF` (`ON`) | Take a long rest after a short round |
| **Rest s** | `10–300` (`60`) | How long the motor stays off after a short round |
| **Resume Level %** | `5–100` (`50`) | After the rest, wait until arousal is at or below this share of the Arousal Limit |
| **Lower Speed** | `ON`/`OFF` (`ON`) | Lower the top speed of the following rounds after a short round |
| **Speed Step %** | `1–50` (`15`) | How much lower each short round makes the speed (points of 100 %) |
| **Lowest Speed %** | `10–100` (`50`) | The speed is never lowered below this |
| **Max Actions (0=no cap)** | `0–50` (`0`) | Most short rounds acted on per session; `0` means no limit |
| **Show Messages** | `ON`/`OFF` (`ON`) | Show the messages on the screen |

## Safety

- **It only ever makes things calmer.** The only motor speed it ever sets is 0, and it only ever
  lowers the speed scale. It never runs the motor itself. When a rest ends, automatic mode takes
  over exactly as after a normal cooldown.
- **During a rest the plugin holds the motor.** While a plugin holds the motor, the firmware's
  arousal stop and Motor Max are not applied. That does not matter here, because the motor is
  held at 0. It is the reason this plugin never sets any other speed. Lower Speed does not take
  the motor: the firmware's stop and Motor Max stay in force.
- **STOP always wins.** STOP, the web page's stop, or switching to manual ends the rest and the
  session. The plugin only goes back to automatic while the device is still in its rest. It never
  restarts the motor after a stop.
- **An orgasm during a rest ends the session.** The device goes to manual mode with the motor at
  0 (`Orgasm during the rest: stopped`). The hand-back waits at least a second after the denial.
- **With Detection Mode Series and Series Gate on, an orgasm that begins more than 15 s into a rest
  is not noticed,** because Series Gate needs the motor to have run in the last 15 s. The session then
  goes on after the rest. Press STOP yourself, or turn Series Gate off (Orgasm Detection settings).
- **Turning the plugin off during a rest is a stop:** the device goes to manual mode with the motor
  at 0. Press automatic to go on.
- **Turning it off during a lowered round** puts the speed back to 100 % at once, so the motor speeds
  up in the middle of the round. Turn it off between sessions if you do not want that.
- **The resume-level wait has no time limit.** If arousal stays above Resume Level, the motor stays
  off. Press STOP, switch to manual, or press automatic to go on.
- Resume Level is a share of your Arousal Limit (with Limit Scaling, the scaled one). A lower limit from another plugin (for
  example [Sensitivity Per Denial](../sensitivity-per-denial)) is not included.
- Do not combine it with another plugin that takes the motor after a denial or sets the speed
  scale (for example [Post-Orgasm Torture](../post-orgasm-torture)).
- Off by default. Nothing is saved: every session starts from scratch.
- Times are in whole seconds. If the device's uptime clock wraps around (after about 24 days),
  that round counts as long and a running rest goes straight to the resume-level wait.

## With other plugins

- When another plugin takes the motor at the same denial, for example the finish phase of a lock plugin, there is
  no rest, and the lower speed still counts. When one takes it during a rest, the rest is over and automatic mode is
  not started again. (Up to 0.1.1 the rest ended a lock's finish phase, and a new lock game could begin after every rest.)
- Use only one plugin that rests or sets the speed scale.

## Firmware

The firmware says when each round starts (`round_start`, from 2.1.3-rc.4 on). On earlier release
candidates of 2.1.3 a round counts the cooldown before it too, so a few short rounds pass as long ones.

Requires the [community firmware](https://github.com/Xboarder56/eom3k-community-firmware/releases/latest) **2.1.3 or newer**, which adds the speed scale
(`set_motor_scale`). It does not run on Maus-Tec's firmware. A plugin cannot check which functions
the firmware has, so on older firmware Lower Speed would stop with an "unresolved function" error.
Install a newer firmware first.

Checked against the firmware's own code on a computer; not yet tried on a device.

## License

MIT
