# MagBound / OpenSmartTimer Smart Lock

Wi-Fi HTTP feature plugin connecting an Edge-o-Matic 3000 (`2.1.0-rc.4+`) to an **OpenSmartTimer** (`/api/v1`) MagBound smart lock.

## The edging game

Set **Edge Goal** above 0, then press **AUTO** to start. The lock starts for **Lock Time** minutes
(that is also the fallback: the lock opens on its own when it runs out, whatever else happens).
The device edges you automatically and every edge counts toward the goal (`Edge 3/5 28:41`, with
the lock time left). At the goal:

- **Unlock After Orgasm** on: the plugin takes the motor at full speed so you can finish, and the
  lock opens right after the orgasm is detected. **Max Finish s** is only a safety cap if no
  orgasm is detected (for example when orgasm detection is not armed on the device).
- **Unlock After Orgasm** off: the lock opens right away.

Ending the game early (**STOP**, or switching to manual) also opens the lock. With Unlock After
Orgasm on, an orgasm detected before the goal ends the game and opens the lock too.

## Lock time per edge

**Time Per Edge** adds that many seconds to the lock on every edge, during the game or on its own
(Edge Goal 0). With **Edges Remove Time** on, each edge removes that time instead. Added time is
capped at **Max Added Time**.

## Settings (`Menu → Plugin Settings → MagBound Smart Lock`)

| Setting | Range / Default | Description |
| --- | --- | --- |
| **Enable Smart Lock** | `ON`/`OFF` (`OFF`) | Master switch (off by default) |
| **Timer Address** | `"smarttimer.local"` | mDNS hostname or IP. Text can't be edited on the device yet: set it in `/sdcard/plugincfg/smart-lock.json` |
| **Edge Goal (0=off)** | `0–100` (`0`) | Edges to reach in the game. `0` turns the game off |
| **Lock Time min (0=no)** | `0–240` (`30`) | Minutes the lock is started for when the game starts. `0` uses a timer you started yourself |
| **Unlock After Orgasm** | `ON`/`OFF` (`OFF`) | At the goal you may finish, and the lock opens after the detected orgasm. Outside a game, a detected orgasm opens the lock |
| **Max Finish s** | `10–600` (`120`) | Longest finish phase if no orgasm is detected |
| **Time Per Edge s** | `0–600` (`0`) | Seconds added to the lock per edge (`0` = off) |
| **Edges Remove Time** | `ON`/`OFF` (`OFF`) | Each edge removes Time Per Edge instead of adding it |
| **Max Added Time min** | `1–120` (`30`) | Hard cap on the total time added |
| **Show Messages** | `ON`/`OFF` (`ON`) | Show edge counts, lock time left, countdowns and unlock messages on the OLED |

## Safety

- If an unlock request fails (Wi-Fi down) it is retried twice. A sealed timer refuses it. Either
  way, the timer's own countdown still opens the lock.
- During the finish phase the plugin holds the motor. **STOP** still works and ends the game.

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
