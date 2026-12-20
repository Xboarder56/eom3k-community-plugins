# MagBound Smart Lock

Wi-Fi HTTP feature plugin connecting an Edge-o-Matic 3000 (`2.1.0-rc.4+`) to a MagBound smart
lock timer. It works with both timer firmwares:

- **OpenSmartTimer** (its `/api/v1`), and
- the **stock** MagBound firmware, through the plain-text routes the vendor documents
  (`/getTimer`, `/setMagnetLock`, `/getLockMode`).

The **Firmware** setting picks one, or lets the plugin ask the timer (the default).

## The edging game

Set **Edge Goal** above 0, then press **AUTO** to start. The lock starts for **Lock Time** minutes
(that is also the fallback: the lock opens on its own when it runs out, whatever else happens).
The device edges you automatically and every edge counts toward the goal (`Edge 3/5 28:41`, with
the lock time left). At the goal:

- **Unlock After Orgasm** on: the plugin takes the motor at full speed so you can finish, and the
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
time than is left opens the timer (on stock firmware it is set to one second and then opens by
itself). Added time is capped at **Max Added Time**.

## Settings (`Menu → Plugin Settings → MagBound Smart Lock`)

| Setting | Range / Default | Description |
| --- | --- | --- |
| **Enable Smart Lock** | `ON`/`OFF` (`OFF`) | Master switch (off by default) |
| **Timer Address** | `"smarttimer.local"` | IP address or mDNS hostname. Use the IP address (a DHCP reservation helps): `.local` names have not been tested on a device. Text can't be edited on the device yet: set it in `/sdcard/plugincfg/smart-lock.json` |
| **Firmware (0=auto)** | `0–2` (`0`) | `0` asks the timer once per session, `1` OpenSmartTimer, `2` stock firmware |
| **Edge Goal (0=off)** | `0–100` (`0`) | Edges to reach in the game. `0` turns the game off |
| **Lock Time min (0=no)** | `0–240` (`30`) | Minutes the lock is started for when the game starts. `0` uses a timer you started yourself |
| **Unlock After Orgasm** | `ON`/`OFF` (`OFF`) | At the goal you may finish, and the lock opens after the detected orgasm. Outside a game, a detected orgasm opens the lock |
| **Max Finish s** | `10–600` (`120`) | Longest finish phase if no orgasm is detected |
| **Time Per Edge s** | `0–600` (`0`) | Seconds added to the lock per edge (`0` = off) |
| **Edges Remove Time** | `ON`/`OFF` (`OFF`) | Each edge removes Time Per Edge instead of adding it |
| **Max Added Time min** | `1–120` (`30`) | Hard cap on the total time added |
| **Show Messages** | `ON`/`OFF` (`ON`) | Show edge counts, lock time left, countdowns and lock messages on the OLED |

## Firmware

With **Firmware** on `0` (auto), the plugin asks the timer once, before its first request of a
session (a session starts with each game; with Edge Goal 0, once after the plugin loads):

- `GET /api/v1/status`. A v1 status reply means OpenSmartTimer.
- Otherwise `GET /getTimer`. A timer reading means stock firmware.
- Something that answers but is neither: `Timer not recognised`, and nothing is sent to it.
- No answer, or a server error: no verdict. It asks again with the next try.

Once chosen, the firmware stays the same for the session, and a request is never sent again
through the other firmware's routes. Setting `1` or `2` skips the question. OpenSmartTimer also
offers the stock routes, so `2` works with either firmware.

### Stock firmware limits

The stock firmware has no "add time" command. The plugin reads the time left, works out the new
total, and sets it. So:

- A time change made by someone else between the read and the set is overwritten. Each change
  also rounds the time left down to whole seconds.
- Before a time change the plugin checks that the timer is closed and running, has at least 3 s
  left, and is not sealed (`/getLockMode`). The new total is at least 1 s and at most 24 hours. A
  change that would pass 24 hours is skipped.
- A **paused** timer takes no time change: a stock "set" would also end the pause. The skipped
  time goes back to the Max Added Time cap.
- A start reads the timer first and never overwrites a running timer. A start or a time change
  whose reply was lost is read back, not sent again.
- An unlock is confirmed by reading the timer back.
- The firmware gives no error codes, so messages are generic (`Lock refused`, `Unlock refused
  (sealed?)`).
- Each edge with Time Per Edge takes 3 requests instead of 1, and an unlock 2.
- The vendor asks for one request at a time. **Close the timer's own web page during a game**, so
  it does not send requests at the same moment.
- The plugin's added-time cap only covers what the plugin itself does to the timer.

## Safety

- An unlock that gets no answer (Wi-Fi down, timer unreachable) is retried every 5 s for 10
  minutes (`Unlock: retrying`). It stops when the timer answers, when the timer refuses it (a
  sealed timer: `Unlock refused (sealed?)`), or when a new game starts. After 10 minutes the
  plugin shows `Unlock failed (offline)`, and later edges add no more lock time. Either way, the
  timer's own countdown still opens the lock.
- A start that fails is retried twice, only while the game still runs. A start the timer refuses
  is not retried (`Lock refused`, or `Lock refused (emergency)` while its emergency input is
  held).
- Added time that the timer refused goes back to the cap. A change whose outcome is unknown
  (timeout, server error) stays counted against it. The total lives in plugin memory, so a device
  restart mid-session starts it over.
- During the finish phase the plugin holds the motor. **STOP** still works and ends the game.

## Changes in 0.3.0

- Stock MagBound firmware support, and the **Firmware** setting (default: ask the timer).
- Unlock retries every 5 s for 10 minutes instead of three quick tries. After a failed unlock,
  edges add no more time.
- A start that fails after the game has ended is no longer retried (it could lock the timer with
  no game running).
- Turning the plugin off during the game or the finish phase ends the game: the motor is handed
  back and the lock opened. **AUTO** during the finish phase does the same.
- A refusal from the timer (HTTP 4xx) on a start or an unlock is reported as such, not as
  "offline", and is not retried. The emergency input has its own message.
- A time change answered with a server error (5xx) stays counted against the cap.
- OpenSmartTimer requests name the plugin (`X-OST-Client: EOM smart-lock`), so they show in the
  timer's activity list.
- After a request is refused for lack of memory on the device, the plugin waits 1 s before the
  next one.

## Changes in 0.2.0

- New edging game: Edge Goal, Lock Time (starts the lock), Unlock After Orgasm, Max Finish s.
  Stopping the game early unlocks.
- Lock time left on edge messages; finish-phase countdown.
- `Edge Mode` (0–3) is replaced by Edge Goal, Time Per Edge and Edges Remove Time.
- `Orgasm Unlock` (0–2) is replaced by Unlock After Orgasm (detected orgasm); the "on orgasm permit"
  option is gone. `Orgasm Hold Before Unlock` is gone: the lock opens right after the orgasm.
- Requests no longer send `operation_id`.
- Saved 0.1.0 settings other than Enable, Timer Address and Show Messages reset to their defaults,
  so the game stays off after upgrading until you set an Edge Goal.
