# Sensitivity Per Denial

> **Needs the EOM3000 community firmware 2.1.0 or newer.**
> [Download it and see how to install it](https://github.com/Xboarder56/eom3k-community-firmware/releases/latest).
> Update the device first, then install the plugin. It is not made for Maus-Tec's own firmware.

Feature plugin for the Edge-o-Matic 3000. Each denial in an automatic session lowers the arousal limit a
little, so later edges stop sooner and an accidental orgasm gets less likely as the session goes on.

- It only ever lowers the limit, for this session. Your saved Arousal Limit is not changed.
- Manual mode and STOP end the session: the limit is back at your setting, and counting starts again.
- If you change the Arousal Limit during a session, the plugin lowers the new one by the same percentage.

## Settings

It ships turned off. Turn it on in the plugin's settings, on the device or on the web page.

| Setting | Values (default) | What it does |
|---|---|---|
| **Enable Sensitivity Per Denial** | `ON`/`OFF` (`OFF`) | Turns the plugin on |
| **Lower Per Denial %** | 1 to 25 (5) | How much of your Arousal Limit each denial takes off |
| **Max Total Lower %** | 1 to 80 (30) | The most it takes off in total |
| **Use Device Denial Count** | `ON`/`OFF` (`OFF`) | Uses the denials on the edging screen, which can include earlier sessions until Reset Denial Count |
| **Show Messages** | `ON`/`OFF` (`ON`) | Shows the new limit on the screen when it changes |

Example with the defaults and an Arousal Limit of 600: 570 after the first denial, 540 after the second, and
420 from the sixth on.

## License

MIT, see [LICENSE](../../LICENSE).
