# Edge Goal

Feature plugin for the Edge-o-Matic 3000. **Requires the community firmware 2.1.3 or later.**
You set a goal, a number of edges or minutes, and start automatic mode. When the goal is reached, the
session ends in one of four ways, drawn by chance. You set how likely each one is.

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
   minutes the session goes on to the first denial after the time. The message says how many edges and
   minutes it took, not which ending was drawn.
3. **The ending:**

| Ending | What happens |
| --- | --- |
| **Nothing** | The session is over |
| **Release** | The motor speeds up from 0 to Release Speed %, over Release Ramp s, and stays there. When an orgasm is detected it fades out over 5 seconds |
| **Ruin** | The same, but when an orgasm is detected the motor is off at once |
| **Keep Going** | The same, but after the orgasm the motor goes on for After Orgasm s, steadily or in waves, and then fades out over 5 seconds. A ramp that is not at its top yet goes on rising |

If no orgasm is detected within Release Max s, the motor stops and `No orgasm seen: stopped` shows.

**The weights.** Each ending has a number from 0 to 5. Nothing 1 and Release 3 means: one in four ends with
nothing, three in four with a release. Only one above 0: always that one. All 0: Nothing.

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
- **Automatic mode during an ending** starts a new session, with the Arousal Limit in force again.
- **Motor Max Speed holds.** The firmware does not apply it to a plugin, so this one reads it ten times a
  second and follows it, also when you change it during an ending.
- **Detection Armed must be on** (Orgasm Detection settings) for the last three endings. If it is off,
  the plugin says so at the start, does not switch it on, and ends with Nothing.
- If anything else sets the motor during an ending (the web page's speed, another plugin), or a step of
  the plugin fails, the motor stops.
- **The Enhancement vibration mode has no denials,** so it never reaches the goal: Session Max ends it.
- Do not use it together with [Post-Orgasm Torture](../post-orgasm-torture) or the game of a lock plugin:
  each wants to end the session in its own way.

## Firmware

Requires the community firmware **2.1.3 or later**. It relies on what that version does when a plugin has
the motor and is turned off or fails, and on its exact clock differences.

To read Motor Max Speed and Detection Armed it asks for the permission `syscfg:read`, which covers all
settings except the Wi-Fi password. It reads only these two and has no network access.

## License

MIT
