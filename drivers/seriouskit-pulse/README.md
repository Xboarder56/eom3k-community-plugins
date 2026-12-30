# SeriousKit Pulse

> **Needs the EOM3000 community firmware 2.1.3 or newer.**
> [Download it and see how to install it](https://github.com/Xboarder56/eom3k-community-firmware/releases/latest).
> Update the device first, then install the plugin. It is not made for Maus-Tec's own firmware.

Feature plugin for the Edge-o-Matic 3000.
It switches the motor output on and off at a set rhythm, for a 12 V solenoid valve connected there
instead of a vibration motor. The firmware makes the pulses, up to 1000 beats a minute. On older
firmware the plugin does not pulse: it says so and holds the motor off.

**Unofficial: not connected with SeriousKit or its maker.** It suits any machine with a 12 V
pilot-operated valve.

> **Little tested on real hardware.** One user has run automatic mode on their machine and says it works
> as expected. Manual mode is new in 0.3.0 and was only run with the firmware's own code on a computer.
> Nobody who wrote this has such a machine. If you try it, please say what works and what does not:
> which valve, which BPM, whether it pulses cleanly.

## Read this first

- **The valve must let air in when it has no power.** STOP, a crash and a power cut all switch the
  output off, and that has to release the suction. Check it before anyone is attached: pull the valve's
  plug with the pumps running. If the suction stays, connect the valve the other way round or do not
  use this plugin.
- **STOP switches only what hangs on the motor output: this valve. The pumps keep running.** Have their
  switch within reach too.
- **A second hose with constant suction stays on after STOP.** Some machines have one that holds the cup
  on, next to the one that the valve pulses. It does not go through this valve, so the device cannot
  release it. It needs a release of its own (a vent, or a fitting you can pull off) that you can reach
  while the cup is on.
- **Limit the vacuum** with a regulator or relief valve on the machine itself, and keep a quick release
  (a fitting you can pull off, or a vent you can open) within reach. The device does not measure the
  vacuum.
- **With the plugin off, automatic mode means constant suction.** The settings below make the motor
  output fully on. Before you connect a vibration motor again, put Motor Min and Max Speed back.
  **The same if the plugin was not loaded or fails at the start: if the beats do not come, press STOP.**
- **A valve that cannot follow the rhythm may stay open: constant suction.** Many will not follow
  1000 BPM ("Will your valve follow?", below).
- Try every new setting with nobody attached first.

## What it is for

A milking machine, for example a SeriousKit, has pumps for vacuum and compressed air that run on their
own, and a pilot-operated valve that switches between suction and release. The valve needs on/off pulses, not a
motor speed.

In automatic mode the firmware stays in charge: at the Arousal Limit the valve goes off,
the cooldown runs, and then the pulses start again. STOP and the sensor checks work as always.
In manual mode you choose the rhythm yourself (next section).

## Manual mode (since 0.3.0)

The speed is the rhythm: the lowest speed is Min BPM, full speed is Max BPM, and the valve always gets
full voltage. Up to 0.2.0 the plugin did nothing in manual mode, so the valve got a steady part voltage.

- **On the device:** turn the knob to a speed. When it has rested for a second, the pulses begin.
  **From firmware 2.1.3-rc.4 on** the screen shows the rhythm ("Plugin 120 BPM") and the knob goes on
  changing it, at once; turned down to nothing it switches the valve off. **On 2.1.3-rc.3** the knob does
  nothing once the pulses run: for another rhythm press MANUAL, which switches the valve off, and turn it again.
- **On the web page:** move the speed slider. After each change the pulses go on at the new rhythm within
  about a second.
- **While you turn, and for that second, the valve gets the steady part voltage of the knob,** as without
  the plugin.
- **The Arousal Limit does nothing in manual mode,** as always.
- STOP, MANUAL, a speed of 0 and turning the plugin off all switch the valve off. It never starts again
  from speed 0 by itself.
- With Phone Link (experimental): if the phone is lost while the plugin pulses, the pulses go on, as in automatic mode.

## What you need

- The [community firmware](https://github.com/Xboarder56/eom3k-community-firmware/releases/latest), 2.1.3 or newer.
- The valve's 12 V coil in place of the motor, on the motor output. A coil needs a diode across it
  (the band towards plus), unless the valve has one built in. Compare the coil's current with what the
  motor output and the power supply can give; if you are not sure, let the output switch a relay or
  a transistor board with its own supply.
- For automatic mode, **Motor Min Speed and Motor Max Speed both at 255** (Motor Max first, as Min cannot be higher). Then
  the valve gets full voltage or none. At a part voltage a solenoid buzzes and gets hot. The plugin checks both
  and does not pulse if they are different: it stops and says so. It never changes them itself.
- **Any vibration mode except Enhancement,** which does not stop at the Arousal Limit. The plugin does not
  pulse in it: it stops and says so. With both speeds at 255 the other modes are all the same.

The motor check in Calibrate Limit holds the valve on: skip it. (With the plugin on, the check fails
after about a second and the valve goes off.)

## Settings (`Menu → Plugin Settings → SeriousKit Pulse`)

| Setting | Range / Default | Description |
| --- | --- | --- |
| **Enable SeriousKit Pulse** | `ON`/`OFF` (`OFF`) | Master switch |
| **Min BPM** | `20–1000` (`40`) | Beats per minute at the start and after each cooldown; in manual mode at the lowest speed |
| **Max BPM** | `20–1000` (`100`) | Beats per minute at the end of the ramp; in manual mode at full speed. Below Min BPM, Min BPM is used throughout |
| **Thrust Duty Cycle %** | `20–80` (`50`) | The share of each beat with the valve on |
| **Min to Max Time s** | `0–600` (`120`) | Automatic mode only: how long it takes from Min to Max BPM. `0` starts at Max BPM |

A change counts from the next beat.

## The rhythm you get

A timer in the firmware switches the output, to about 1 ms, whatever the screen, the SD card or Wi-Fi
do. That is calculated and tested with the firmware's code on a computer, not measured on a device.

| Set | One beat | On and off at 50 % | The shorter of the two at 20 % or 80 % |
| --- | --- | --- | --- |
| 40 BPM | 1500 ms | 750 ms | 300 ms |
| 100 BPM | 600 ms | 300 ms | 120 ms |
| 250 BPM | 240 ms | 120 ms | 48 ms |
| 500 BPM | 120 ms | 60 ms | 24 ms |
| 750 BPM | 80 ms | 40 ms | 16 ms |
| 1000 BPM | 60 ms | 30 ms | 12 ms |

## Will your valve follow?

The device can do 1000 BPM. **Many valves cannot.** A pilot-operated valve needs perhaps 10 to 50 ms to
open and about as long to close; its data sheet says how long. When on or off is not clearly longer
than that, it no longer opens and closes fully. Then it hums, or stays in one position: closed, or
**open, which is constant suction**. The hoses and the cup need time to fill and empty as well.

So start slow, with nobody attached, and raise Max BPM in small steps. Watch a vacuum gauge: the
suction has to drop fully in every beat. Go back a step when it no longer does, or when the valve
sounds different.

## When it stops

Each of these ends with the valve off and the device in manual mode. Press automatic, or set a manual speed, to start again.

- STOP, or pressing MANUAL, also in the middle of a beat. (Without this plugin the motor keeps its
  speed when you switch to manual.)
- Turning the plugin off in a session, or removing it.
- Motor Min or Max Speed changed during a session, or Enhancement mode chosen, as soon as it would matter.
- Another plugin taking the motor, such as Dynamic Round Limits for its rest or
  [Post-Orgasm Torture](../../features/post-orgasm-torture), or setting pulses of its own. Do not
  combine them. (A plugin that only lowers the speed changes nothing here: at 255 there is nothing to lower.)

An orgasm does not stop it, as it does not stop the motor in automatic mode. Press STOP.

## Limits you should know

- **If the device is held up, the pulses go on** for up to about 5 seconds; then the firmware switches the
  motor off. Meanwhile the Arousal Limit does nothing and the buttons are not read. STOP on the web page
  works.
- **If the plugin itself fails** (for example when the device runs out of memory), the pulses go on as well,
  at the last rhythm, and the firmware switches the motor off after about 5 seconds, until you start
  again. "Plugin error" on the screen is a reason to press STOP.
- **The pulses may show in the pressure reading.** If the machine moves you or the sensor with every
  beat, the device can take beats for squeezes: arousal climbs in step with the beats, and it stops too
  early. Nobody has measured this. Watch the pressure on the web page with the machine running and you at
  rest: if it moves with the beat, a higher Arousal Limit or another place for the sensor may help.
- A Bluetooth toy connected at the same time does not get the beats but their average: at a duty cycle of
  50 % it runs steadily at half speed.

## Permissions

To read Motor Min Speed, Motor Max Speed and Vibration Mode it asks for `syscfg:read`. That covers all
the device's settings except the Wi-Fi password; there is no narrower one. The plugin reads only
those three, and it has no network access.

## License

MIT, see [LICENSE](../../LICENSE)
