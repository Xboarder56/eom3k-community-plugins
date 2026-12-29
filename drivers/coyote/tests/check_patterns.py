#!/usr/bin/env python3
"""The six patterns of the built plugin, tick by tick, against the list below.

usage: mt-sdk build && python3 drivers/coyote/tests/check_patterns.py

The list was made from the unit's own preset files: pulse period in ms / height, one pair for each
100 ms. (Pulsating is the same 8 ticks three times there.) In the plugin a pattern is a text, and a
character of it a place in two more texts: see send_frame in plugin.mtp.
"""
import json
import pathlib
import sys

PRESETS = {
    "Breathing": """
        10/0 10/20 10/40 10/60 10/80 10/100 10/100 10/100 10/0 10/0 10/0 10/0""",
    "Tide": """
        10/0 12/17 13/33 15/50 16/67 18/83 19/100 21/92 22/84 24/76 25/68 27/0 28/17 30/33 31/50
        33/67 34/83 36/100 37/92 39/84 40/76 42/68 10/0""",
    "Pulsating": """
        10/100 10/0 10/100 10/67 10/33 10/0 10/0 10/0""",
    "Heartbeat": """
        112/100 112/100 112/100 112/100 112/100 112/100 10/0 10/0 10/0 10/0 10/0 10/75 10/83 10/92
        10/100 10/0 10/0 10/0 10/0 10/0 10/0 10/0 10/0 10/0 10/0 10/75 10/83 10/92 10/100 10/0 10/0
        10/0 10/0 10/0 10/0""",
    "Rhythmic": """
        10/0 10/20 10/40 10/60 10/80 10/100 10/0 10/25 10/50 10/75 10/100 10/0 10/33 10/67 10/100
        10/0 10/50 10/100 10/0 10/100 10/0 10/100 10/0 10/100 10/0 10/100 10/0""",
    "Tease": """
        10/0 12/25 14/50 17/75 19/100 21/100 23/100 26/0 28/0 30/0 10/0 12/25 14/50 17/75 19/100
        21/100 23/100 26/0 28/0 30/0 10/0 12/25 14/50 17/75 19/100 21/100 23/100 26/0 28/0 30/0 10/0
        12/25 14/50 17/75 19/100 21/100 23/100 26/0 28/0 30/0 10/0 10/100 10/0 10/100 10/0 10/100
        10/0 10/100 10/0 10/100 10/0 10/100 10/0 10/100 10/0 10/100 10/0 10/100 10/0 10/100 10/0
        10/100 10/0""",
}


def texts(node):
    if isinstance(node, dict):
        for value in node.values():
            yield from texts(value)
    elif isinstance(node, list):
        for value in node:
            yield from texts(value)
    elif isinstance(node, str):
        yield node


def patterns(plugin):
    """The patterns in the order of the setting, each a list of (period, height)."""
    tables = [t for t in texts(plugin["functions"]["send_frame"]) if len(t) == 43]
    waves = [t for t in texts(plugin["functions"]["read_settings"]) if t[0] in "0<Z" and len(t) >= 8]
    assert len(tables) == 2 and len(waves) == len(PRESETS), "the plugin keeps its patterns in another way now"
    period = [112 if c == "z" else ord(c) - 38 for c in tables[0]]
    height = [100 if c == "~" else ord(c) - 33 for c in tables[1]]
    return [[(period[ord(c) - 48], height[ord(c) - 48]) for c in wave] for wave in waves]


def main():
    built = pathlib.Path(__file__).resolve().parent.parent / "dist" / "plugin.json"
    failed = False
    for (name, text), have in zip(PRESETS.items(), patterns(json.loads(built.read_text(encoding="utf-8")))):
        want = [tuple(map(int, pair.split("/"))) for pair in text.split()]
        wrong = [i for i, pair in enumerate(want) if have[i : i + 1] != [pair]]
        good = not wrong and len(have) == len(want)
        failed |= not good
        print(f"{name}: {len(have)} ticks" + (", as in the preset" if good else f", {len(want)} wanted, first wrong at {wrong[:1]}"))
    return failed


if __name__ == "__main__":
    sys.exit(main())
