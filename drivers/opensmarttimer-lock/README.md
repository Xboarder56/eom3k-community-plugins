# OpenSmartTimer Lock

> **Needs the EOM3000 community firmware 2.1.3 or newer.**
> [Download it and see how to install it](https://github.com/Xboarder56/eom3k-community-firmware/releases/latest).
> Update the device first, then install the plugin. It is not made for Maus-Tec's own firmware.

Wi-Fi HTTP feature plugin connecting an Edge-o-Matic 3000 to a MagBound smart
lock timer that runs the **OpenSmartTimer** firmware, through its JSON `/api/v1`.

For a timer on the stock MagBound firmware, install [MagBound Lock](../magbound-lock) instead.

## Replaces smart-lock

This plugin and [MagBound Lock](../magbound-lock) replace the old `smart-lock` plugin, which
drove both firmwares through a Firmware setting. To move over:

1. Remove `smart-lock` from the device (the web page's **Plugins** list, or delete
   `plugins/smart-lock/` from the SD card).
2. Install this plugin.
3. Enter its settings again: they are not carried over from `smart-lock`.

## The edging game

Set **Edge Goal** above 0, then press **AUTO** to start. The lock starts for **Lock Time** minutes
(that is also the fallback: the lock opens on its own when it runs out, whatever else happens).
The device edges you automatically and every edge counts toward the goal (`Edge 3/5 28:41`, with
the lock time left). At the goal:

- **Unlock After Orgasm** on: the plugin runs the motor at your Motor Max Speed so you can finish, and the
  lock opens right after the orgasm is detected. **Max Finish s** is only a safety cap if no
  orgasm is detected (for example when orgasm detection is not armed on the device).
- **Unlock After Orgasm** off: the lock opens right away.

Ending the game early also opens the lock: **STOP**, switching to manual, pressing **AUTO** during
the finish phase, or turning **Enable Smart Lock** off (during the finish phase the plugin stops
the motor and hands it back first). With Unlock After Orgasm on, an orgasm detected before the
goal ends the game and opens the lock too.

If the timer is already running when the game starts, it is left as it is (`Lock already
active?`) and the game goes on.

## Lock time per edge

**Time Per Edge** adds that many seconds to the lock on every edge, during the game or on its own
(Edge Goal 0). With **Edges Remove Time** on, each edge removes that time instead. Removing more
time than is left opens the timer. Added time is capped at **Max Added Time**.

Edges made while the lock is starting count toward the new lock session and are sent once it has
started. A time change still waiting from before a game is dropped when the game starts (it stays
counted against the cap).

## Settings (`Menu → Plugin Settings → OpenSmartTimer Lock`)

| Setting | Range / Default | Description |
| --- | --- | --- |
| **Enable Smart Lock** | `ON`/`OFF` (`OFF`) | Master switch (off by default) |
| **Timer Address** | `"smarttimer.local"` | IP address or mDNS hostname. Use the IP address (a DHCP reservation helps): `.local` names have not been tested on a device. Text can't be edited on the device yet: set it in `/sdcard/plugincfg/opensmarttimer-lock.json` |
| **Edge Goal (0=off)** | `0–100` (`0`) | Edges to reach in the game. `0` turns the game off |
| **Lock Time min (0=no)** | `0–240` (`30`) | Minutes the lock is started for when the game starts. `0` uses a timer you started yourself |
| **Unlock After Orgasm** | `ON`/`OFF` (`OFF`) | At the goal you may finish, and the lock opens after the detected orgasm. Outside a game, a detected orgasm opens the lock |
| **Max Finish s** | `10–600` (`120`) | Longest finish phase if no orgasm is detected |
| **Time Per Edge s** | `0–600` (`0`) | Seconds added to the lock per edge (`0` = off) |
| **Edges Remove Time** | `ON`/`OFF` (`OFF`) | Each edge removes Time Per Edge instead of adding it |
| **Max Added Time min** | `1–120` (`30`) | Hard cap on the total time added |
| **Show Messages** | `ON`/`OFF` (`ON`) | Show edge counts, lock time left, countdowns and lock messages on the OLED |

## Requests

| What | Request |
| --- | --- |
| Start the lock | `POST /api/v1/timer/start` `{"duration_ms":…}` |
| Add or remove time | `POST /api/v1/timer/adjust` `{"delta_ms":…}` |
| Unlock | `POST /api/v1/timer/release` `{}` |
| Read the time left | `GET /api/v1/status` |

Every request names the plugin (`X-OST-Client: EOM opensmarttimer-lock`), so it shows in the
timer's activity list.

## Safety

- An unlock that gets no answer (Wi-Fi down, timer unreachable) is retried every 5 s for 10
  minutes (`Unlock: retrying`). It stops when the timer answers, when the timer refuses it (a
  sealed timer: `Unlock refused (sealed?)`), or when a new game starts. After 10 minutes the
  plugin shows `Unlock failed (offline)`. After a failed or refused unlock, later edges add no
  more lock time. Either way, the timer's own countdown still opens the lock.
- A start that fails is retried twice, only while the game still runs. A start the timer refuses
  is not retried (`Lock refused`, or `Lock refused (emergency)` while its emergency input is
  held).
- Added time that the timer refused (HTTP 4xx) goes back to the cap. A time change whose reply
  was lost (timeout, server error) stays counted against it: it is never sent again or read
  back. The total lives in plugin memory, so a device restart mid-session starts it over.
- Turning **Enable Smart Lock** off drops any time change still waiting, gives it back to the
  cap, and sends nothing more except the unlock.
- During the finish phase the plugin holds the motor. **STOP** still works and ends the game.
- After a request is refused for lack of memory on the device, the plugin waits 1 s before the
  next one.

## Changes in 0.3.3

- With Unlock After Orgasm on, the first message of a game says so if **Detection Armed** is off on the device. The
  lock then opens only after Max Finish s. Turn it on in Main Menu > Orgasm Detection.

## Changes in 0.3.2

- **Needs firmware 2.1.3 (from 2.1.3-rc.4 on).** On older firmware the game does not start and the lock is not
  touched: stay on 0.3.1 there, and do not run it together with Dynamic Round Limits.
- **The game, and the lock with it, starts only when a person starts automatic mode:** AUTO on the device, the
  web page or a phone. Up to 0.3.1 another plugin that starts automatic mode again after a rest of its own
  (Dynamic Round Limits) counted as AUTO: the next game began, and the lock closed again, for as long as the
  session ran.
- Turned on in the middle of a session, it waits for the next one.
- **The finish phase runs at your Motor Max Speed,** no longer always at full speed. For this the plugin asks for
  one more permission, `syscfg:read` (it reads that one setting), so it is updated on the web page, not on the
  device's screen.

## Changes in 0.3.0 (from smart-lock 0.2.0)

- Split from `smart-lock`: this plugin speaks only OpenSmartTimer's `/api/v1`. There is no
  Firmware setting.
- Unlock retries every 5 s for 10 minutes instead of three quick tries. After a failed or refused
  unlock, edges add no more time.
- A start that fails after the game has ended is no longer retried (it could lock the timer with
  no game running).
- Turning the plugin off during the game or the finish phase ends the game: the motor is handed
  back and the lock opened. **AUTO** during the finish phase does the same.
- A refusal from the timer (HTTP 4xx) on a start or an unlock is reported as such, not as
  "offline", and is not retried. The emergency input has its own message.
- A time change answered with a server error (5xx) stays counted against the cap.
- Edges made while the lock is starting stay counted against the cap of the new lock session.
- Requests name the plugin (`X-OST-Client`).

## Changes in smart-lock 0.2.0

- New edging game: Edge Goal, Lock Time (starts the lock), Unlock After Orgasm, Max Finish s.
  Stopping the game early unlocks.
- Lock time left on edge messages; finish-phase countdown.
- `Edge Mode` (0–3) is replaced by Edge Goal, Time Per Edge and Edges Remove Time.
- `Orgasm Unlock` (0–2) is replaced by Unlock After Orgasm (detected orgasm); the "on orgasm permit"
  option is gone. `Orgasm Hold Before Unlock` is gone: the lock opens right after the orgasm.
- Requests no longer send `operation_id`.
- Saved 0.1.0 settings other than Enable, Timer Address and Show Messages reset to their defaults,
  so the game stays off after upgrading until you set an Edge Goal.
