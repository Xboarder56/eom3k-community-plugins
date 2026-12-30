# DG-Lab Coyote 3.0 Driver

> **Needs the EOM3000 community firmware 2.1.3 or newer.**
> [Download it and see how to install it](https://github.com/Xboarder56/eom3k-community-firmware/releases/latest).
> Update the device first, then install the plugin. It is not made for Maus-Tec's own firmware.

**Experimental: version 0.2.0 has not been tried on a real unit yet, only with a pretended one.**

Bluetooth driver for the **DG-Lab Coyote 3.0** two-channel e-stim unit. Unofficial, not
connected with DG-Lab.

Each channel has a job: follow the motor with a pattern, give shocks when an orgasm is denied, or both.
**Shocks are off until you give a channel that job.**

## Before you use it

- Electrodes only below the waist, never where the current can pass through the chest.
- Not with a pacemaker or other implant, and not with heart trouble. The notices that came with your unit
  have the full list ([a copy of the maker's guide](https://manuals.plus/dg-lab/coyote-030-coyote-e-stim-powerbox-3-0-manual)).
- Start with low maxima. The same number feels different with other electrodes and in another place.

## Coming from 0.1.2

The setting **Mode** is gone. After the update channel A follows the motor and channel B is off, whatever
Mode was. Your maxima, the pattern and Alternate A/B stay. Heartbeat is slower and
Tease longer than before: all patterns are now as in the unit's own presets.

| You had | Set now |
| --- | --- |
| Mode 1 with channel B | **B Job** `1` |
| Mode 2 (zap only) | **A Job** `2`, and **A Shock Max** to what your Channel A Limit was |
| Mode 3 (both) | **A Job** `3`, and **A Shock Max** |

The same for B. For a shock as strong at every edge as the old zap: **Shock Start** `100`, **Shock Step** `0`.
A user of Mode 2 should do this before the next session, because channel A now follows the motor.

## Settings

| Setting | Range (default) | |
| --- | --- | --- |
| **A Job**, **B Job** | 0-3 (A `1`, B `0`) | `0` off, `1` follows the motor, `2` shocks only, `3` both |
| **A Motor Max**, **B Motor Max** | 0-200 (`25`, `0`) | Strength at full motor speed. Before: Channel A/B Limit |
| **A Shock Max**, **B Shock Max** | 0-200 (`20`) | No shock is ever stronger |
| **Pattern** | 1-6 (`1`) | Breathing, Tide, Pulsating, Heartbeat, Rhythmic, Tease |
| **B Pattern** | 0-6 (`0`) | `0`: the same as A |
| **Alternate A/B Phase** | off | With the same pattern on both: B half a pattern later |
| **Shock Hits** | 1-5 (`1`) | Hits in one shock |
| **Hit Length** | 1-5 (`3`) | In tenths of a second |
| **Hit Gap** | 1-20 (`5`) | In tenths of a second |
| **Feel** | 1-4 (`1`) | `1` smooth, `2` rough, `3` single knocks (at most one in a hit of 0.1 s), `4` snap: a very short crack every 0.1 s, with Hit Length `1` just one |
| **Shock Start %** | 10-100 (`50`) | The first shock of a session, in percent of Shock Max |
| **Shock Step %** | 0-50 (`10`) | Added with every edge, up to 100 %. `0`: always the same |
| **Silent After Edges** | 0-100 (`0`) | After so many edges the Coyote is silent until the next session. The last edge's shock still comes. `0`: never |
| **Orgasm Shock s** | 0-60 (`0`) | After an orgasm the shock channels play their pattern at Shock Max for so long, once a session. `0`: off |
| **Quiet Time s** | 5-120 (`10`) | See below |
| **Test Shock** | 0-100 (`0`) | **Every change of this number gives one shock at Shock Max.** The number itself means nothing. See below |

A changed setting works after half a second at most. A shock that is playing keeps its hits and its strength
in percent.

## Finding the right feeling

Turn the motor off and change **Test Shock** to any other number: one shock follows within about half a second, with the
hits and the feel as they are set, at the full Shock Max (Shock Start and Shock Step do not count). It works in manual
mode and needs no session. Nothing happens while the motor runs or a shock plays. It is not an edge, and Quiet
Time follows it as after any shock. STOP ends it. Connecting the Coyote or starting the device never gives one.

## Why not every denial gives a shock

A shock makes muscles contract. The pressure sensor sees that, and it can look like the next edge or an
orgasm. So that a shock cannot cause the next one:

- While a shock plays, every denial and orgasm is ignored.
- After it, a denial counts again only when the motor has run for **Quiet Time** without a break. A sooner one
  gives no shock, does not make the next one stronger and is not counted.
- An orgasm within Quiet Time after a shock is ignored too.

If your rounds are shorter than Quiet Time, set it lower. A plugin that switches the motor off and on every
few seconds keeps Quiet Time from ever being reached.

## A session

A session begins when you start automatic mode, and ends with STOP or manual mode. Shocks only come in a
session. The rest of another plugin, such as Dynamic Round Limits, does not end it: the count and the strength go on.

Manual mode follows the knob. It has no denials and so no shocks, but Test Shock works there.

**Silent After Edges** quiets the Coyote only. The motor and the session go on; to end those after a number
of edges use [Edge Goal](../../features/edge-goal). In manual mode the Coyote plays again once the motor has been
at 0 and is turned up.

If the Coyote connects in the middle of a session (also after a lost link), it follows the motor, the first
shock needs Quiet Time, and the strength begins at Shock Start again. With Silent After Edges set it stays
silent as if they had been reached, because the edges so far are not known.

## The unit's own wheel

While a channel plays, turn its wheel **down** and the plugin keeps the change, as a share: from 20 down to 10
means half, for the pattern and for shocks. Turning up is taken back at once. To get the full strength again,
change one of that channel's maxima or connect again. In the moments when the plugin itself changes the strength a
turn can be lost: turn once more. While nothing plays the strength goes back to 0.

## Stopping

- STOP (on the device, its web page or an app) and manual mode end a shock. Following the motor ends with
  the motor.
- **Firmware older than 2.1.3-rc.4 gives no shocks at all.** Following the motor works. The oldest ones do
  not tell a toy's plugin about a STOP, so a shock would run on.
- **If the EOM loses power or the link drops in the middle of a shock, it can no longer send a stop.** What the
  unit then does is not known yet: DG-Lab does not say, and nobody has tried it. Keep the unit's own switch in
  reach.
