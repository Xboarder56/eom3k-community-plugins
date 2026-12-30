# We-Vibe Driver

> **Needs the EOM3000 community firmware 2.1.3 or newer.**
> [Download it and see how to install it](https://github.com/Xboarder56/eom3k-community-firmware/releases/latest).
> Update the device first, then install the plugin. It is not made for Maus-Tec's own firmware.

If the scan does not find the toy: a 2.1.3 installed before the update of 30 December 2026 has to be installed again.

Bluetooth driver for We-Vibe toys with one, two or three motors. The toy follows the motor speed of the
Edge-o-Matic 3000.

Unofficial, not connected with We-Vibe or its maker.

**Untested on real hardware.** The commands come from the
[Buttplug project](https://github.com/buttplugio/buttplug) (see [Source](#source)). The plugin was checked
on a computer against the commands in that project's tests. Nobody has tried it with a toy yet.

## Safety

- **It is not known what a toy does when the Bluetooth link is lost** (out of range, or the EOM is switched off
  or restarts). It may keep running at its last speed. The EOM cannot send a stop over a link that is gone.
  Keep the toy's own button within reach.
- Try it in your hand first: start, change of speed, STOP, and what happens when you switch the EOM off.
- Every stop of the EOM sends the toy a stop. Half a second later the plugin sends it once more. A stop
  takes the place of an older speed that still waits to be sent.

## Models

The plugin knows a toy by its Bluetooth name, which must be exactly one of these. "Levels" is the number of steps
from off to full speed.

| Bluetooth name | Motors | Levels | Commands |
| --- | --- | --- | --- |
| `Bloom`, `Ditto`, `Jive`, `Pivot`, `Rave`, `Verge`, `Wish` | 1 | 15 | old |
| `Cougar`, `4 Plus`, `4_Plus`, `4plus`, `classic`, `Classic` (We-Vibe 4 Plus), `Gala`, `Nova`, `Sync` | 2 | 15 | old |
| `Moxie`, `Jive 2`, `Jive Lite` | 1 | 12 | 8-bit |
| `Vector` | 2 | 12 | 8-bit |
| `Melt`, `Melt 2`, `Wand`, `Wand 2` | 1 | 22 | 8-bit |
| `Bond`, `Nelson` (Bond) | 1 | 27 | 8-bit |
| `Nova2`, `Nova_2`, `Nova 2` | 2 | 27 | 8-bit |
| `Sync O`, `Sync Lite` | 1 | 30 | Chorus |
| `Chorus`, `skeena` (Chorus), `Sync 2`, `Sync Go` | 2 | 30 | Chorus |
| `Chorus Pro` | 3 | 30 | Chorus Pro |

Other devices can have a name like `Bond` or `Wand` too. If a device does not have the We-Vibe command
characteristic, the plugin sends it nothing.

At connect, Buttplug switches the motors of the old models on for a moment (level 9 of 15). This plugin leaves
that out: it has the form of an ordinary speed command, so the first real speed does the same.

## Setup

1. Install the plugin: see [Installing a plugin](../../README.md#installing-a-plugin).
2. Close the maker's app on your phone. A toy that is connected to a phone may not be found.
3. Make the toy ready to connect, as its manual says.
4. On the EOM, scan for Bluetooth devices and connect the toy.

The toy gets a stop when it connects, and then follows the motor speed.

## Settings

| Setting | Range | Default | What it does |
| --- | --- | --- | --- |
| **Enabled** | on, off | on | Off stops the toy and keeps it stopped while it is connected |
| **Motor 1 Max %** | 0 to 100 | 100 | The level of motor 1 at the EOM's full speed, in percent of its top level. 0: this motor stays off |
| **Motor 2 Max %** | 0 to 100 | 100 | The same for motor 2, if the toy has one |
| **Motor 3 Max %** | 0 to 100 | 100 | The same for motor 3 (Chorus Pro only) |

A change is used within about half a second.

Which motor is which, as Buttplug has it: on the Chorus Pro, motor 1 is the internal one, motor 2 the external
tip and motor 3 the external base. On the toys with two motors, motor 1 should be the internal one and motor 2
the external one. This is not checked.

## Limits

- A very low speed is a stop: with 12 levels, that is an EOM speed of 10 or less.
- No battery level, and none of the toy's own patterns.
- If you change the speed with the toy's own button, the EOM does not know it. Its next speed or stop counts.

## Commands

All are written, with response, to the characteristic `f000c000-0451-4000-b000-000000000000`. `a`, `b` and `c`
are the levels of motor 1, 2 and 3. For a toy with one motor, `b` is the same as `a`. The bytes are hexadecimal.

| Commands | Running | Stop |
| --- | --- | --- |
| old | `0F 03 00 ab 00 03 00 00` (`ab` is one byte: 16 x a + b) | `0F 00 00 00 00 00 00 00` |
| 8-bit | `0F 03 00 b+3 a+3 s 00 00` | the same |
| Chorus | `0F 03 00 a b s 00 00` | the same |
| Chorus Pro | `E0 b a c 00 00 00 00 00 pb pa pc 00 00 00 00` | `E0 00 00 00 00 00 00 00 00 AA AA AA 00 00 00 00` |

`s` is 1 if motor 1 is on, plus 2 if motor 2 is on. `pa`, `pb` and `pc` are `03` if that motor is on, `AA` if it
is off.

## Source

Names, numbers of motors, levels and commands are from the
[Buttplug project](https://github.com/buttplugio/buttplug) (Nonpolynomial Labs, BSD 3-Clause): its `wevibe`,
`wevibe-8bit` and `wevibe-chorus` protocols and their tests. The plugin's code is its own.
