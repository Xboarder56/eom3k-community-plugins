#!/usr/bin/env python3
"""Write every built plugin as one compact, ready-to-install file.

usage: python3 tools/compact_plugins.py [out_dir]     (default: dist/install)

Run `mt-sdk build` first. Each <plugin>/dist/plugin.json is written to <out_dir>/<name>.json
with the whitespace taken out, where <name> is the plugin's "name". The device reads it the same
way; the file is less than half the size, so it fits the web page's install limit and needs less
memory while the device loads it.

One member is added, "warning_id": the number of the warning in the plugin's listing.json (README.md,
"Getting it into the list"), "" if there is none. The device keeps it with the plugin, so that an
update that comes with another warning is not installed without showing it.

Fails if a plugin has no valid name or no listing.json, two plugins share a name, a file is still over
the install limit, or a member is in a plugin.json twice.
"""
import json
import pathlib
import re
import sys
import zlib

INSTALL_MAX = 49152  # the device web page's largest plugin file (48 KB)
NAME = re.compile(r"^[A-Za-z0-9_-]{1,32}$")
SKIP = {".git", "node_modules", "tools", "api"}


class PluginError(Exception):
    """One or more problems, a line each."""


def _once(pairs):
    keys = [k for k, _ in pairs]
    if len(set(keys)) != len(keys):
        raise PluginError(f"a member twice: {next(k for k in keys if keys.count(k) > 1)!r}")
    return dict(pairs)


def parse_plugin(text):
    """The plugin.json, read so that there is only one way to read it. With the same member twice, the
    device takes the first and most readers of JSON the last; at the top level the device also
    ignores letter case, and ends a name at a NUL. So the names there are small letters and "_"."""
    try:
        doc = json.loads(text, object_pairs_hook=_once)
    except ValueError as e:
        raise PluginError(f"not valid JSON: {e}") from None
    if not isinstance(doc, dict):
        raise PluginError("not a JSON object")
    odd = [k for k in doc if not re.fullmatch(r"[a-z_]+", k)]
    if odd:
        raise PluginError(f"members with other names than small letters and _: {odd}")
    return doc


def read_listing(folder):
    """The plugin's listing.json: {"list": bool, "warning": text}."""
    try:
        listing = json.loads((folder / "listing.json").read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise PluginError('no listing.json: add one, {"list": true, "warning": ""} (see README.md, "Writing a plugin")') from None
    except ValueError as e:
        raise PluginError(f"listing.json is not valid JSON: {e}") from None
    if not isinstance(listing, dict) or set(listing) != {"list", "warning"} or \
            not isinstance(listing["list"], bool) or not isinstance(listing["warning"], str):
        raise PluginError('listing.json must be {"list": true or false, "warning": "a text, or empty"}')
    return listing


def warning_id(warning):
    return f"{zlib.crc32(warning.encode('utf-8')):08x}" if warning else ""


def built(root, problems):
    """Every built plugin as (its dist/plugin.json, the compact file's JSON and bytes, its
    listing.json); what is wrong with one goes to problems, as "<file>: <why>"."""
    seen = {}
    found = False
    for src in sorted(root.glob("*/*/dist/plugin.json")):
        if src.relative_to(root).parts[0] in SKIP or not (src.parent.parent / "plugin.mtp").exists():
            continue  # not a plugin folder, or a build left over from a removed plugin
        rel = src.relative_to(root)
        found = True
        try:
            doc = parse_plugin(src.read_text(encoding="utf-8"))
            listing = read_listing(src.parent.parent)
        except PluginError as e:
            problems.append(f"{src.parent.parent.relative_to(root)}: {e}")
            continue
        name = doc.get("name")
        if not isinstance(name, str) or not NAME.match(name):
            problems.append(f"{rel}: no valid plugin name")
            continue
        if name in seen:
            problems.append(f"{rel}: name {name} is also used by {seen[name]}")
            continue
        seen[name] = rel
        # Near the top, where the device finds it without reading the whole file.
        head = {k: doc[k] for k in ("name", "display_name", "version") if k in doc}
        doc = {**head, "warning_id": warning_id(listing["warning"]), **{k: v for k, v in doc.items() if k not in head and k != "warning_id"}}
        data = json.dumps(doc, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
        if len(data) > INSTALL_MAX:
            problems.append(f"{rel}: {name}.json is {len(data)} bytes, over the {INSTALL_MAX}-byte install limit")
            continue
        yield src, doc, data, listing
    if not found:
        problems.append("no built plugins found: run `mt-sdk build` first")


def main() -> int:
    root = pathlib.Path(__file__).resolve().parent.parent
    out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else root / "dist" / "install"
    out.mkdir(parents=True, exist_ok=True)
    problems = []
    for src, doc, data, _ in built(root, problems):
        (out / f"{doc['name']}.json").write_bytes(data)
        print(f"{doc['name']}.json  {len(data):6d} bytes  (from {src.relative_to(root)}, {src.stat().st_size} bytes)")
    for problem in problems:
        print(f"::error::{problem}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
