# Edge Goal

> **Needs the EOM3000 community firmware 2.1.3 or newer.**
> [Download it and see how to install it](https://github.com/Xboarder56/eom3k-community-firmware/releases/latest).
> Update the device first, then install the plugin. It is not made for Maus-Tec's own firmware.

Feature plugin for the Edge-o-Matic 3000.
You set a goal, a number of edges or minutes, and start automatic mode. When the goal is reached, the
session ends in one of four ways, drawn by chance. You set how likely each one is, and long rounds make
the good endings more likely.

Checked against the firmware's own code on a computer; not yet tried on a device.

## Read this first

- **Release, Ruin and Keep Going run the motor past your Arousal Limit.** They are off until you give
  them a weight above 0. Nothing stops the motor at the limit then: it goes on until an orgasm is
  detected or the time is over. Set Motor Max Speed to what you can take for that long.
- **They depend on orgasm detection.** If your orgasm is not detected, the motor runs on until
  Release Max s is over (2 minutes, unless you change it). Press STOP. Detection can also be wrong the
  other way: a row of deliberate squeezes can count as an orgasm.
- **Every ending is motor off, then manual mode.** The plugin never starts automatic mode, and it
  changes none of the device's settings, the Arousal Limit included.
- Try it with nothing attached first, and keep STOP within reach.

## A session

1. **Edging.** Automatic mode as always. The plugin counts the denials and the time.
2. **The goal.** It is checked at each denial, so the motor is off at that moment. With a goal in
   minutes the session goes on to the first denial after the time. `Goal reached` shows, not which ending
   was drawn.
3. **The ending:**

| Ending | What happens |
| --- | --- |
| **Nothing** | The session is over |
| **Release** | The motor speeds up from 0 to Release Speed %, over Release Ramp s, and stays there. When an orgasm is detected it fades out over 5 seconds |
| **Ruin** | The same, but when an orgasm is detected the motor is off at once |
| **Keep Going** | The same, but after the orgasm the motor goes on for After Orgasm s, steadily or in waves, and then fades out over 5 seconds. A ramp that is not at its top yet goes on rising |

If no orgasm is detected within Release Max s, the motor stops.

The last message says why the session ended and how it went: `Session over. 10 edges, 7 held, luck 50 %`.

**The weights.** Each ending has a number from 0 to 5. Nothing 1 and Release 3 means: one in four ends with
nothing, three in four with a release (before luck, below). Only one above 0: always that one, unless luck
leaves nothing of it. All 0: Nothing. An ending with 0 is never drawn.

**Luck.** The ending is partly earned. Luck starts at 0 in every session. A round is the time from the motor
starting to the denial, without the pause. Each round of Good Round s or longer ("held") adds Earned Step % to
luck, each one shorter than Short Round s takes it off, and it stays between -100 and 100. Good luck makes Release
and Keep Going more likely and Nothing and Ruin less, bad luck the other way round. At 100 only Release and Keep
Going are left, at -100 only Nothing and Ruin (Nothing, if you chose neither). Luck shows only in the last message.
Earned Step 0 means chance alone.

| All four weights at 1 | Nothing | Release | Ruin | Keep Going |
| --- | --- | --- | --- | --- |
| Luck 0 | 25 % | 25 % | 25 % | 25 % |
| Luck 50 | 12.5 % | 37.5 % | 12.5 % | 37.5 % |
| Luck -50 | 37.5 % | 12.5 % | 37.5 % | 12.5 % |

**Random Extra.** Up to this many edges (or minutes) are added to the goal, drawn at the start and
never shown.

**Session Max** ends everything, edging and endings, with the motor off. It also ends a session in
which no edge ever comes.

An orgasm before the goal changes nothing: the device goes on as it does without the plugin.

## Settings (`Menu → Plugin Settings → Edge Goal`)

| Setting | Range / Default | Description |
| --- | --- | --- |
| **Enable Edge Goal** | `ON`/`OFF` (`OFF`) | With it on, every automatic session that you start has a goal |
| **Goal 0=Edges 1=Min** | `0–1` (`0`) | What the goal counts |
| **Goal** | `1–720` (`10`) | Edges or minutes. A change during the session counts from the next denial |
| **Random Extra (hidden)** | `0–100` (`0`) | Up to this many more |
| **Session Max min** | `5–720` (`90`) | The longest session. With a goal in minutes, set it higher than the goal and the extra |
| **End: Nothing** | `0–5` (`1`) | Weight of this ending |
| **End: Release** | `0–5` (`0`) | Weight of this ending |
| **End: Ruin** | `0–5` (`0`) | Weight of this ending |
| **End: Keep Going** | `0–5` (`0`) | Weight of this ending |
| **Release Speed %** | `10–100` (`100`) | Top speed of the last three, as a share of Motor Max Speed |
| **Release Ramp s** | `5–120` (`30`) | Time from 0 to that speed |
| **Release Max s** | `30–600` (`120`) | The longest wait for an orgasm, ramp included |
| **After Orgasm s** | `1–120` (`15`) | Keep Going only: how long the motor goes on |
| **Earned Step %** | `0–50` (`10`) | How much one good or short round changes luck. `0`: chance alone |
| **Good Round s** | `10–600` (`60`) | A round this long or longer is a good one |
| **Short Round s** | `5–300` (`20`) | A round shorter than this is a short one. Above Good Round it counts as Good Round |
| **Wave Low % (100=steady)** | `10–100` (`100`) | Keep Going only: the speed swings between this share and the full one |
| **Wave Period s** | `1–30` (`2`) | One swing down and up |
| **Show Messages** | `ON`/`OFF` (`ON`) | One message at the goal and one at the end. A message covers the screen until you press a button; STOP works under it |

## Safety

- **STOP always wins,** on the device and on the web page: motor off, session over. So do turning the
  plugin off or removing it while it runs the motor.
- **Manual mode during an ending** turns the motor off too. While the device is still edging, manual mode
  does what it does without the plugin: the motor keeps its speed.
- **Turned off while the device is still edging,** automatic mode goes on without a goal and without
  Session Max.
- **Automatic mode during an ending** ends the ending: the device edges again, with the Arousal Limit in force.
  There is no new goal, and Session Max still counts from the start. For a new session go to manual mode first.
- **Motor Max Speed holds.** The firmware does not apply it to a plugin, so this one reads it ten times a
  second and follows it, also when you change it during an ending.
- **Detection Armed must be on** (Orgasm Detection settings) for the last three endings. If it is off,
  the plugin says so at the start, does not switch it on, and ends with Nothing.
- If the motor's speed is changed from outside during an ending, or a step of the plugin fails, the motor stops.
- **The Enhancement vibration mode has no denials,** so it never reaches the goal: Session Max ends it.

## With other plugins

- **Goes with** [Dynamic Round Limits](../dynamic-round-limits) (0.1.2 or newer),
  [Sensitivity Per Denial](../sensitivity-per-denial) and the drivers for Bluetooth toys. A rest of another plugin does
  not start the session again: the count, luck and Session Max go on. Session Max also ends a session while another
  plugin has the motor. A lower limit or a rest changes how long rounds are, and so your luck.
- **The lock plugins** ([MagBound](../../drivers/magbound-lock), [OpenSmartTimer](../../drivers/opensmarttimer-lock),
  0.3.2 or newer): edge penalties go with it. If the lock's game has a goal, whichever goal comes first can end the
  session for both, and the lock's finish phase and an ending here want the motor at the same time. Use one goal.
- **Not together with** [Post-Orgasm Torture](../post-orgasm-torture): both want to end the session. One of them lets go,
  and nothing runs on, but which one is chance.

## Firmware

Requires the [community firmware](https://github.com/Xboarder56/eom3k-community-firmware/releases/latest) **2.1.3 or newer**. It relies on what that version does when a plugin has
the motor and is turned off or fails, on its exact clock differences, and for luck on `round_start` (from
2.1.3-rc.4 on; before, luck stays 0).

To read Motor Max Speed and Detection Armed it asks for the permission `syscfg:read`, which covers all
settings except the Wi-Fi password. It reads only these two and has no network access.

## License

MIT
