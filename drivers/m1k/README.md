# Mercury 1000 (M1K) Bluetooth Driver

> **Needs the EOM3000 community firmware 2.1.0 or newer.**
> [Download it and see how to install it](https://github.com/Xboarder56/eom3k-community-firmware/releases/latest).
> Update the device first, then install the plugin. It is not made for Maus-Tec's own firmware.

Experimental Bluetooth LE driver for the **Maus-Tec Mercury 1000 (M1K)** on the
Edge-o-Matic 3000. It drives the M1K over Bluetooth the way the EOM drives it over the
Maus-Link cable: the M1K follows the EOM's motor speed and stops whenever the EOM stops.

## Safety

- **Experimental: not yet tried with a device.**
- **Current M1K firmware keeps its motor running if the Bluetooth link drops** (EOM restart,
  out of range, EOM or M1K power loss, disconnecting it from the EOM menu). The EOM cannot send
  a stop over a link that is gone. Keep the M1K's own stop control within reach, and test with
  nothing attached first.
- **Current M1K firmware has no Bluetooth pairing:** other devices in range can connect to the
  M1K and control it.
- The **keepalive** (below) only helps with M1K firmware that stops by itself when commands stop
  arriving. Current M1K firmware does not.

## Setup

1. Install the plugin (see the repository README) and restart the EOM.
2. Make the M1K discoverable from its Bluetooth pairing menu.
3. On the EOM, scan for Bluetooth devices and connect the M1K, as with other toys. The plugin
   matches devices whose Bluetooth name starts with `Mercury` (for example `Mercury Control`). An
   M1K given another Bluetooth name is not found.
4. With nothing attached, check that the M1K follows the EOM's motor speed and that STOP stops it.

The M1K starts stopped when it connects and follows the next motor speed change.

## Settings (`Menu → Plugin Settings → Mercury 1000`)

| Setting | Range / Default | Description |
| --- | --- | --- |
| **Enabled** | `ON`/`OFF` (`ON`) | `OFF` stops the M1K and keeps it stopped while it stays connected |
| **Max Speed** | `1–255` (`255`) | The EOM's full motor speed is sent as this M1K speed; lower speeds scale with it |
| **Secure Link** | `ON`/`OFF` (`OFF`) | Encrypt and bond the Bluetooth link before driving the M1K. Needs M1K firmware with Bluetooth pairing; current firmware has none, so leave it off for now |

With **Secure Link** on, the M1K gets no speed commands until the link is encrypted. If that
fails, the EOM shows "M1K: secure link failed" and sends the M1K only stops.

## Commands

The plugin writes the same TS-code text the EOM sends over the Maus-Link cable, with write
response, to the M1K's command characteristic (service
`9e509237-9609-4bd8-aec1-1fabe37efd39`, characteristic `e4e9bb1a-dbe8-4626-9c9e-eecf2eebfb16`):

| EOM | Sent to the M1K |
| --- | --- |
| Motor speed above 0 | `T00BV<speed>` + line feed (`<speed>` is 1–255, scaled by **Max Speed**) |
| Motor speed 0 | `S01BV0` + line feed (stop) |

Every stop on the EOM (the STOP button, a stop from a connected app, the motor going to 0, the
end of a session) sends the stop. The stop is also sent when the M1K connects (with **Secure
Link** on too), when **Enabled** is turned off, and once more a second after each stop. A speed
that **Max Speed** scales down to 0 is sent as the stop.

### Keepalive

While the motor speed is above 0, the plugin resends the current speed command about once a
second. M1K firmware that stops its motor when commands stop arriving then keeps running only
while the EOM is alive and connected. With current M1K firmware the keepalive does nothing.
