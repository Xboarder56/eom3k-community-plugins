#!/usr/bin/env python3
"""Make the plugin list the device's web page shows (Plugins > Browse plugins), and check it.

usage: python3 tools/plugin_index.py build [out_dir]     (default: dist/site)
       python3 tools/plugin_index.py check <dir>

build: run `mt-sdk build` first. Writes <out_dir>/index.json and, next to it, every listed plugin as
<name>.json, the same compact file tools/compact_plugins.py writes. Nothing in index.json is written
by hand:

  name, title, version, description, author, permissions   from the compiled plugin.json
  group      from the folder and the @type: "Bluetooth toys", "Other hardware", "Features"
  firmware   the oldest firmware it runs on, computed (see firmware_needed)
  size, crc32, sha256   of the file; crc32 as the device's pluginInstall takes it
  file, path   the file next to index.json, and the plugin's folder in this repository
  warning    from the plugin's listing.json, what a user must know before installing it

listing.json stands next to plugin.mtp and has exactly two members: "list" (false: a test plugin that
is not offered) and "warning" (a text, "" if there is nothing to warn of). A plugin without one fails
the build, so that nobody forgets to say "Untested on real hardware".

check: the folder holds index.json and exactly the files it names, each with the size and checksums it
says, and nothing else. CI runs it on what it is about to publish: this is all that may go on the
site. build ends with the same check.

The page trusts nothing in here either: the limits below are those of the page
(web/ui/src/js/plugin_store.js in the firmware repository), which refuses a list outside them.
"""
import hashlib
import json
import pathlib
import re
import sys
import zlib

import compact_plugins

ROOT = pathlib.Path(__file__).resolve().parent.parent
FORMAT = 1
LIST_MAX_BYTES = 65536
LIST_MAX_PLUGINS = 100
TEXT_MAX = 300
VERSION = r"\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?"
FOLDER = re.compile(r"(drivers|features)/[A-Za-z0-9_-]+")
GROUPS = ["Bluetooth toys", "Other hardware", "Features"]


class ListError(Exception):
    """One or more problems, a line each."""


def version_key(version):
    """For sorting versions as SemVer does: 2.1.0-rc.9 < 2.1.0-rc.10 < 2.1.0 < 2.1.1."""
    core, _, pre = version.partition("-")
    parts = [(0, int(p), "") if p.isdigit() else (1, 0, p) for p in pre.split(".")] if pre else []
    return [int(n) for n in core.split(".")], not pre, parts


def api_manifests(root):
    """The firmware versions in api/, oldest first: [(version, names of functions, of events)].
    The version is the file name's: a manifest's own "version" may be a git description."""
    out = []
    for path in (root / "api").glob("eom3k-*.json"):
        doc = json.loads(path.read_text(encoding="utf-8"))
        out.append((path.stem[len("eom3k-"):], {f["name"] for f in doc["functions"]}, {e["name"] for e in doc["events"]}))
    return sorted(out, key=lambda m: version_key(m[0]))


def declared_firmware(platforms):
    """The oldest firmware @platforms names, None if it names none. Each entry is an alternative."""
    found = []
    for entry in platforms if isinstance(platforms, list) else []:
        m = re.fullmatch(rf"file:(?:.*/)?eom3k-({VERSION})\.json", str(entry)) or \
            re.fullmatch(rf"eom3k\s*(?:>=|~>)\s*({VERSION})", str(entry))
        if m:
            found.append(m.group(1))
    return min(found, key=version_key) if found else None


def names_used(doc):
    """The names of the actions a compiled plugin calls, and of the events it handles."""
    calls = set()

    def walk(value):
        if isinstance(value, dict):
            for key, inner in value.items():
                calls.add(key)
                walk(inner)
        elif isinstance(value, list):
            for inner in value:
                walk(inner)

    events = doc.get("events") or {}
    walk(list(events.values()))
    walk(list((doc.get("functions") or {}).values()))
    return calls, set(events)


def firmware_needed(doc, manifests):
    """The oldest firmware the plugin runs on: what it declares, or newer if it uses a function or an
    event that came later. Older firmware loads it all the same and says nothing: a call it does not
    know ends the handler (the motor may then stay on), and an event it does not know never comes."""
    needed = declared_firmware(doc.get("platforms"))
    if needed is None:
        raise ListError("@platforms names no EOM3K firmware version")
    calls, events = names_used(doc)
    # What the oldest manifest has may be older still: there the plugin's own word counts.
    for i, (version, functions, known_events) in enumerate(manifests):
        if i == 0:
            old_functions, old_events = functions, known_events
            continue
        if (calls & functions - old_functions or events & known_events - old_events) and \
                version_key(version) > version_key(needed):
            needed = version
        old_functions, old_events = old_functions | functions, old_events | known_events
    return needed


def read_listing(folder):
    try:
        listing = json.loads((folder / "listing.json").read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise ListError('no listing.json: add one, {"list": true, "warning": ""} (see README.md, "Writing a plugin")') from None
    except ValueError as e:
        raise ListError(f"listing.json is not valid JSON: {e}") from None
    if not isinstance(listing, dict) or set(listing) != {"list", "warning"} or \
            not isinstance(listing["list"], bool) or not isinstance(listing["warning"], str):
        raise ListError('listing.json must be {"list": true or false, "warning": "a text, or empty"}')
    return listing


def group_of(folder, doc):
    if doc.get("type") == "ble_driver":
        return GROUPS[0]
    return GROUPS[1] if folder.startswith("drivers/") else GROUPS[2]


def entry_for(folder, doc, data, warning, manifests):
    return {
        "name": doc["name"],
        "title": doc.get("display_name") or doc["name"],
        "version": doc.get("version"),
        "group": group_of(folder, doc),
        "description": doc.get("description") or "",
        "author": doc.get("author") or "",
        "warning": warning,
        "firmware": firmware_needed(doc, manifests),
        "permissions": doc.get("permissions") or [],
        "size": len(data),
        "crc32": zlib.crc32(data),
        "sha256": hashlib.sha256(data).hexdigest(),
        "file": doc["name"] + ".json",
        "path": folder,
    }


def entry_problems(p):
    """What the page would refuse in one entry (or show badly)."""
    out = []
    for key in ("name", "title", "version", "group", "description", "author", "warning", "firmware", "sha256", "file", "path"):
        text = p.get(key)
        if not isinstance(text, str) or len(text) > TEXT_MAX or not (text == "" or text.isprintable()):
            out.append(f'"{key}" is not a text of at most {TEXT_MAX} characters on one line')
    if out:
        return out
    if not compact_plugins.NAME.match(p["name"]):
        out.append("no valid name")
    if p["file"] != p["name"] + ".json":
        out.append('"file" is not the name with .json')
    for key in ("version", "firmware"):
        if not re.fullmatch(VERSION, p[key]):
            out.append(f'"{key}" {p[key]!r} is not a version (1.2.3, or 1.2.3-rc.1)')
    if p["group"] not in GROUPS:
        out.append(f'"group" is none of {GROUPS}')
    if not FOLDER.fullmatch(p["path"]):
        out.append('"path" is not a plugin folder')
    perms = p.get("permissions")
    if not isinstance(perms, list) or not all(isinstance(x, str) for x in perms):
        out.append('"permissions" is not a list of texts')
    for key, most in (("size", compact_plugins.INSTALL_MAX), ("crc32", 0xFFFFFFFF)):
        if type(p.get(key)) is not int or not (key == "crc32" or p[key] > 0) or not 0 <= p[key] <= most:
            out.append(f'"{key}" is out of range')
    return out


def check(folder):
    """Raises ListError unless the folder is a list as described above; returns its plugins."""
    folder = pathlib.Path(folder)
    problems = []
    raw = b""
    try:
        raw = (folder / "index.json").read_bytes()
        index = json.loads(raw)
    except (OSError, ValueError) as e:
        raise ListError(f"index.json: {e}") from None
    if len(raw) > LIST_MAX_BYTES:
        problems.append(f"index.json is {len(raw)} bytes, over {LIST_MAX_BYTES}")
    plugins = index.get("plugins") if isinstance(index, dict) else None
    if not isinstance(plugins, list) or not all(isinstance(p, dict) for p in plugins) or index.get("format") != FORMAT:
        raise ListError(f'index.json is not {{"format": {FORMAT}, "plugins": [...]}}')
    if not 0 < len(plugins) <= LIST_MAX_PLUGINS:
        problems.append(f"{len(plugins)} plugins: at least 1, at most {LIST_MAX_PLUGINS}")

    expected = {"index.json"}
    for p in plugins:
        bad = entry_problems(p)
        name = p.get("name")
        if not bad and p["file"].lower() in {f.lower() for f in expected}:
            bad.append("listed twice (letter case does not count)")
        if not bad:
            expected.add(p["file"])
            path = folder / p["file"]
            data = path.read_bytes() if path.is_file() and not path.is_symlink() else None
            if data is None:
                bad.append("its file is missing")
            elif len(data) != p["size"] or zlib.crc32(data) != p["crc32"] or hashlib.sha256(data).hexdigest() != p["sha256"]:
                bad.append("its file is not the one the list describes")
            else:
                doc = json.loads(data)
                if (doc.get("name"), doc.get("version"), doc.get("permissions") or []) != (p["name"], p["version"], p["permissions"]):
                    bad.append("the file's name, version or permissions are not the list's")
        problems += [f"{name}: {b}" for b in bad]
    extra = {str(f.relative_to(folder)) for f in folder.rglob("*") if not f.is_dir() or f.is_symlink()} - expected
    problems += [f"{f}: does not belong on the site" for f in sorted(extra)]
    if problems:
        raise ListError("\n".join(problems))
    return plugins


def build(root, out):
    manifests = api_manifests(root)
    problems = []
    plugins = []
    files = {}
    if out.exists() and any(out.iterdir()):
        raise ListError(f"{out} is not empty: give a new folder")
    for src, doc, data in compact_plugins.built(root, problems):
        folder = src.parent.parent
        rel = folder.relative_to(root).as_posix()
        try:
            listing = read_listing(folder)
            if not listing["list"]:
                print(f"{doc['name']}: not listed (listing.json)")
                continue
            entry = entry_for(rel, doc, data, listing["warning"], manifests)
            bad = entry_problems(entry)
            if bad:
                raise ListError("\n".join(bad))
        except ListError as e:
            problems += [f"{rel}: {line}" for line in str(e).splitlines()]
            continue
        plugins.append(entry)
        files[entry["file"]] = data
    if problems:
        raise ListError("\n".join(problems))
    plugins.sort(key=lambda p: (GROUPS.index(p["group"]), p["title"].lower(), p["name"]))
    out.mkdir(parents=True, exist_ok=True)
    for name, data in files.items():
        (out / name).write_bytes(data)
    index = {"format": FORMAT, "plugins": plugins}
    (out / "index.json").write_text(json.dumps(index, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    return check(out)


def main(argv):
    try:
        if argv[:1] == ["build"] and len(argv) <= 2:
            out = pathlib.Path(argv[1]) if len(argv) > 1 else ROOT / "dist" / "site"
            plugins = build(ROOT, out)
        elif argv[:1] == ["check"] and len(argv) == 2:
            out = pathlib.Path(argv[1])
            plugins = check(out)
        else:
            print(__doc__.split("\n\n")[1], file=sys.stderr)
            return 2
    except ListError as e:
        for line in str(e).splitlines():
            print(f"::error::{line}")
        return 1
    for p in plugins:
        print(f"{p['name']} {p['version']}  firmware {p['firmware']}+  {p['size']} bytes  {p['group']}" + ("  (warning)" if p["warning"] else ""))
    print(f"{len(plugins)} plugins listed, {(out / 'index.json').stat().st_size} bytes of list")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
