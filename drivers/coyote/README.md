# DG-Lab Coyote 3.0 Driver

Bluetooth Low Energy driver for the **DG-Lab Coyote 3.0** dual-channel e-stim unit on Edge-o-Matic 3000 firmware `2.1.0-rc.4+`.

## Settings (`Menu → Plugin Settings → DG-Lab Coyote 3`)

| Setting | Range / Default | Description |
| --- | --- | --- |
| **Mode** | `1–3` (`1`) | `1` = Follow Motor speed, `2` = Denial Zap only (fires when *Denied* increments), `3` = Follow Motor + full-limit Denial Zap |
| **Channel A Limit** | `0–200` (`25`) | Hardware `0xBF` soft limit and max strength for Channel A (`0` disables Channel A) |
| **Channel B Limit** | `0–200` (`0`) | Hardware `0xBF` soft limit and max strength for Channel B (`0` disables Channel B by default) |
| **Pattern** | `1–6` (`1`) | `1` = Breathing, `2` = Tide, `3` = Pulsating, `4` = Heartbeat, `5` = Rhythmic, `6` = Tease |
| **Alternate A/B Phase** | `ON`/`OFF` (`OFF`) | Offsets Channel B by half a pattern cycle so pulses ping-pong between A and B |
| **Denial Zap Duration** | `1–10 s` (`2 s`) | Burst length when *Denied* ticks up in Mode `2` or `3` |
