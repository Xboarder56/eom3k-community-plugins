# SeriousKit Pulse

Feature plugin for the Edge-o-Matic 3000. **Requires the community firmware 2.1.3 or later.**
It switches the motor output on and off at a set rhythm, for a 12 V solenoid valve connected there
instead of a vibration motor.

**Unofficial: not connected with SeriousKit or its maker.** It suits any machine with a 12 V
pilot-operated valve.

> **Not tested on real hardware.** Nobody who worked on this has such a machine. It was only run with
> the firmware's own code on a computer. If you try it, please
> [open an issue](https://github.com/Xboarder56/eom3k-community-plugins/issues) and say what works
> and what does not: which valve, which BPM, whether it pulses cleanly.

## Read this first

- **The valve must let air in when it has no power.** STOP, a crash and a power cut all switch the
  output off, and that has to release the suction. Check it before anyone is attached: pull the valve's
  plug with the pumps running. If the suction stays, connect the valve the other way round or do not
  use this plugin.
- **STOP stops only the valve. The pumps keep running.** Have their switch within reach too.
- **Limit the vacuum** with a regulator or relief valve on the machine itself, and keep a quick release
  (a fitting you can pull off, or a vent you can open) within reach. The device does not measure the
  vacuum.
- **With the plugin off, automatic mode means constant suction.** The settings below make the motor
  output fully on. Before you connect a vibration motor again, put Motor Min and Max Speed back.
- Try every new setting with nobody attached first.

## What it is for

A milking machine, for example a SeriousKit, has pumps for vacuum and compressed air that run on their
own, and a pilot-operated valve that switches between suction and release. The valve needs on/off pulses, not a
motor speed.

It works in automatic mode, and the firmware stays in charge: at the Arousal Limit the valve goes off,
the cooldown runs, and then the pulses start again. STOP and the sensor checks work as always.

## What you need

- Firmware 2.1.3 or later.
- The valve's 12 V coil in place of the motor, on the motor output. A coil needs a diode across it
  (the band towards plus), unless the valve has one built in. Compare the coil's current with what the
  motor output and the power supply can give; if you are not sure, let the output switch a relay or
  a transistor board with its own supply.
- **Motor Min Speed and Motor Max Speed both at 255** (Motor Max first, as Min cannot be higher). Then
  the valve gets full voltage or none. At a part voltage a solenoid buzzes and gets hot. The plugin checks both
  and does not pulse if they are different: it stops and says so. It never changes them itself.
- **Any vibration mode except Enhancement,** which does not stop at the Arousal Limit. The plugin does not
  pulse in it: it stops and says so. With both speeds at 255 the other modes are all the same.

Leave the knob alone in manual mode: there it sets a part speed, which is a part voltage for the valve. The motor check in
Calibrate Limit holds the valve on for 3 seconds: skip it.

## Settings (`Menu → Plugin Settings → SeriousKit Pulse`)

| Setting | Range / Default | Description |
| --- | --- | --- |
| **Enable SeriousKit Pulse** | `ON`/`OFF` (`OFF`) | Master switch |
| **Min BPM** | `20–250` (`40`) | Beats per minute at the start and after each cooldown |
| **Max BPM** | `20–250` (`100`) | Beats per minute at the end of the ramp. Below Min BPM, Min BPM is used throughout |
| **Thrust Duty Cycle %** | `20–80` (`50`) | The share of each beat with the valve on |
| **Min to Max Time s** | `0–600` (`120`) | How long it takes from Min to Max BPM. `0` starts at Max BPM |

A change counts from the next beat.

## The rhythm you get

The device writes the motor output about every 28 ms. The average rhythm and the average share are
right, but a single beat is on for a whole number of those steps. The plugin takes the nearest: most beats are
within half a step (15 ms) of the set time, and some are off by a whole step when the device is busy. A
break is never shorter than 60 ms. Calculated with the firmware's code:

| Set | Beats per minute | Valve on, set | Valve on, average | Real share |
| --- | --- | --- | --- | --- |
| 40 BPM, 50 % | 40 | 750 ms | 750 ms | 50 % |
| 100 BPM, 50 % | 100 | 300 ms | 299 ms | 50 % |
| 200 BPM, 50 % | 200 | 150 ms | 149 ms | 50 % |
| 250 BPM, 50 % | 250 | 120 ms | 119 ms | 49 % |
| 100 BPM, 30 % | 100 | 180 ms | 179 ms | 30 % |
| 100 BPM, 70 % | 100 | 420 ms | 420 ms | 70 % |
| 250 BPM, 30 % | 150 | 120 ms | 119 ms | 30 % |
| 250 BPM, 70 % | 150 | 280 ms | 280 ms | 70 % |

- **250 BPM is the limit, and only at 50 %.** On and off are each set to 120 ms at least, so away from 50 %
  the top is lower: 200 BPM at 40 or 60 %, 150 at 30 or 70 %, 100 at 20 or 80 %. A lower Update
  Frequency lowers it too.
- Faster rhythms, such as the 1000 BPM some older firmware offered, are not possible in a plugin.
- Whether your valve keeps up is a separate question. If it only hums or stays in one position, go slower.

## When it stops

Each of these ends with the valve off and the device in manual mode. Press automatic to start again.

- STOP, or switching to manual, also in the middle of a beat. (Without this plugin the motor keeps its
  speed when you switch to manual.)
- Turning the plugin off in a session.
- Motor Min or Max Speed changed during a session, or Enhancement mode chosen, as soon as it would matter.
- Another plugin taking the motor or lowering the speed, such as Dynamic Round Limits or
  [Post-Orgasm Torture](../../features/post-orgasm-torture). Do not combine them.

An orgasm does not stop it, as it does not stop the motor in automatic mode. Press STOP.

## Limits you should know

- **If the device is held up, the valve stays as it is.** Normally that is a fraction of a second. If a beat
  is on and the device does not come back, the firmware switches the motor off after about 5 seconds.
- **If the plugin itself fails during a beat** (for example when the device runs out of memory), the valve can
  stay on for about 5 seconds. Then the firmware switches the motor off, until you start again. "Plugin error" on the
  screen is a reason to press STOP.
- **The pulses may show in the pressure reading.** If the machine moves you or the sensor with every
  beat, the device can take beats for squeezes: arousal climbs in step with the beats, and it stops too
  early. Nobody has measured this. Watch the pressure on the web page with the machine running and you at
  rest: if it moves with the beat, a higher Arousal Limit or another place for the sensor may help.
- A Bluetooth toy connected at the same time gets the same pulses, full speed or off.

## Permissions

To read Motor Min Speed, Motor Max Speed, Vibration Mode and Update Frequency it asks for `syscfg:read`. That covers all
the device's settings, the Wi-Fi password included; there is no narrower one. The plugin reads only
those four, and it has no network access.

## License

MIT, see [LICENSE](../../LICENSE)
