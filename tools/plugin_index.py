#!/usr/bin/env python3
"""Make the plugin list the device's web page shows (Plugins > Browse plugins), and check it.

usage: python3 tools/plugin_index.py build [out_dir] [measuring program]     (default: dist/site, none)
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
  warning_id   its number, which is in the file too (compact_plugins.py)
  memory     optional: what the plugin holds in the device's memory while it is loaded, in bytes.
             "data" is ordinary memory, the one Free heap counts; "code" is its compiled code, in memory
             that nothing else can use as long as there is room (about 25 KB for all plugins together).
             Measured with the program tools/plugin_memory/build.sh makes, if one is given. A list
             made without it is as valid: the page then says nothing about memory

device.txt says the same for the device's own Update Plugins, which reads it a line at a time (the
firmware's include/util/plugin_list.h): a first line "eom-plugins 1", then for each plugin its name,
version, firmware, size, crc32 (8 hex digits), warning_id and permissions (a JSON array), with tabs
between them, and a last line "end <how many>".

listing.json stands next to plugin.mtp and has exactly two members: "list" (false: a test plugin that
is not offered) and "warning" (a text, "" if there is nothing to warn of). A plugin without one fails
the build, so that nobody forgets to say "Untested on real hardware".

check: the folder holds index.json, the device.txt that belongs to it, and exactly the files it names, each with the size and checksums it
says, and nothing else. CI runs it on what it is about to publish: this is all that may go on the
site. build ends with the same check.

The page trusts nothing in here either: the limits below are those of the page
(web/ui/src/js/plugin_store.js in the firmware repository), which refuses a list outside them.
"""
import hashlib
import json
import pathlib
import re
import subprocess
import sys
import zlib

import compact_plugins

ROOT = pathlib.Path(__file__).resolve().parent.parent
FORMAT = 1
LIST_MAX_BYTES = 65536
LIST_MAX_PLUGINS = 100
TEXT_MAX = 300
MEMORY_MAX = 262144
VERSION = r"\d+\.\d+\.\d+(?:-[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*)?"
FOLDER = re.compile(r"(drivers|features)/[A-Za-z0-9_-]+")
GROUPS = ["Bluetooth toys", "Other hardware", "Features"]


ListError = compact_plugins.PluginError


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


# Firmware whose final version is still to come: the first test version that has all of its manifest.
# The list then names that one, or a device with the test version would leave the plugin alone (a test
# version counts as older than its final one). Take the line out some time after the final version is
# out; until then it does no harm, as the final version is newer.
FIRST_BUILD = {"2.1.3": "2.1.3-rc.4"}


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


def group_of(folder, doc):
    if doc.get("type") == "ble_driver":
        return GROUPS[0]
    return GROUPS[1] if folder.startswith("drivers/") else GROUPS[2]


def entry_for(folder, doc, data, warning, manifests):
    firmware = firmware_needed(doc, manifests)
    return {
        "name": doc["name"],
        "title": doc.get("display_name") or doc["name"],
        "version": doc.get("version"),
        "group": group_of(folder, doc),
        "description": doc.get("description") or "",
        "author": doc.get("author") or "",
        "warning": warning,
        "warning_id": doc["warning_id"],
        "firmware": FIRST_BUILD.get(firmware, firmware),
        "permissions": doc.get("permissions") or [],
        "size": len(data),
        "crc32": zlib.crc32(data),
        "sha256": hashlib.sha256(data).hexdigest(),
        "file": doc["name"] + ".json",
        "path": folder,
    }


# The device's limits: a line, and a plugin's version and permissions (include/util/plugin_list.h and
# transfer.h in the firmware repository).
LINE_MAX = 400
VERSION_MAX = 23
PERMISSIONS_MAX = 255
PERMISSION = re.compile(r"[a-z_]+:(?:[a-z_]+|\*)")


def device_list(plugins):
    """The text of device.txt."""
    lines = ["eom-plugins 1"]
    for p in plugins:
        permissions = json.dumps(p["permissions"], separators=(",", ":"))
        lines.append("\t".join([p["name"], p["version"], p["firmware"], str(p["size"]), f"{p['crc32']:08x}", p["warning_id"], permissions]))
    return "\n".join(lines + [f"end {len(plugins)}"]) + "\n"


def entry_problems(p):
    """What the page would refuse in one entry (or show badly)."""
    out = []
    for key in ("name", "title", "version", "group", "description", "author", "warning", "warning_id", "firmware", "sha256", "file", "path"):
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
        if not re.fullmatch(VERSION, p[key]) or len(p[key]) > VERSION_MAX:
            out.append(f'"{key}" {p[key]!r} is not a version (1.2.3, or 1.2.3-rc.1) of at most {VERSION_MAX} characters')
    if p["group"] not in GROUPS:
        out.append(f'"group" is none of {GROUPS}')
    if not FOLDER.fullmatch(p["path"]):
        out.append('"path" is not a plugin folder')
    if p["warning_id"] != compact_plugins.warning_id(p["warning"]):
        out.append('"warning_id" is not the number of "warning"')
    perms = p.get("permissions")
    if not isinstance(perms, list) or not all(isinstance(x, str) and PERMISSION.fullmatch(x) for x in perms):
        out.append('"permissions" is not a list of permissions, such as "net:http" or "ui:*"')
    elif len(json.dumps(perms, separators=(",", ":"))) > PERMISSIONS_MAX:
        out.append('"permissions" are too many for the device')
    for key, most in (("size", compact_plugins.INSTALL_MAX), ("crc32", 0xFFFFFFFF)):
        if type(p.get(key)) is not int or not (key == "crc32" or p[key] > 0) or not 0 <= p[key] <= most:
            out.append(f'"{key}" is out of range')
    if "memory" in p:
        m = p["memory"]
        if not isinstance(m, dict) or set(m) != {"data", "code"} or \
                not all(type(n) is int and 0 <= n <= MEMORY_MAX for n in m.values()) or m["data"] == 0:
            out.append('"memory" is not {"data": bytes, "code": bytes}')
    return out


def measure(program, files):
    """{file name: {"data", "code"}}: what each file, a path, takes once the device has loaded it."""
    run = subprocess.run([str(program), *map(str, files)], capture_output=True, text=True)
    found = {}
    for line in run.stdout.splitlines():
        data, code, path = line.split(" ", 2)
        found[pathlib.Path(path).name] = {"data": int(data), "code": int(code)}
    if run.returncode != 0 or set(found) != {f.name for f in files}:
        raise ListError(f"the memory could not be measured: {run.stderr.strip() or run.returncode}")
    return found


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

    expected = {"index.json", "device.txt"}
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
                try:
                    doc = compact_plugins.parse_plugin(data.decode("utf-8"))
                    said = [doc.get("name"), doc.get("version"), doc.get("permissions") or [], doc.get("warning_id")]
                    if said != [p["name"], p["version"], p["permissions"], p["warning_id"]]:
                        bad.append("the file's name, version, permissions or warning are not the list's")
                except ValueError as e:
                    bad.append(f"its file: {e}")
                except ListError as e:
                    bad.append(f"its file: {e}")
        problems += [f"{name}: {b}" for b in bad]
    if not problems:
        text = device_list(plugins)
        path = folder / "device.txt"
        if not path.is_file() or path.is_symlink() or path.read_bytes() != text.encode("ascii"):
            problems.append("device.txt is not the one that belongs to index.json")
        if any(len(line) > LINE_MAX for line in text.splitlines()):
            problems.append("device.txt has a line too long for the device")
    extra = {str(f.relative_to(folder)) for f in folder.rglob("*") if not f.is_dir() or f.is_symlink()} - expected
    problems += [f"{f}: does not belong on the site" for f in sorted(extra)]
    if problems:
        raise ListError("\n".join(problems))
    return plugins


def build(root, out, program=None):
    manifests = api_manifests(root)
    problems = []
    plugins = []
    files = {}
    if out.exists() and any(out.iterdir()):
        raise ListError(f"{out} is not empty: give a new folder")
    for src, doc, data, listing in compact_plugins.built(root, problems):
        folder = src.parent.parent
        rel = folder.relative_to(root).as_posix()
        try:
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
    if program is not None and plugins:
        memory = measure(program, [out / p["file"] for p in plugins])
        for p in plugins:
            p["memory"] = memory[p["file"]]
    index = {"format": FORMAT, "plugins": plugins}
    (out / "index.json").write_text(json.dumps(index, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    (out / "device.txt").write_bytes(device_list(plugins).encode("ascii"))
    return check(out)


def main(argv):
    try:
        if argv[:1] == ["build"] and len(argv) <= 3:
            out = pathlib.Path(argv[1]) if len(argv) > 1 else ROOT / "dist" / "site"
            plugins = build(ROOT, out, pathlib.Path(argv[2]).resolve() if len(argv) > 2 else None)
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
        print(f"{p['name']} {p['version']}  firmware {p['firmware']}+  {p['size']} bytes  {p['group']}" +
              (f"  memory {p['memory']['data']} + {p['memory']['code']}" if "memory" in p else "") + ("  (warning)" if p["warning"] else ""))
    print(f"{len(plugins)} plugins listed, {(out / 'index.json').stat().st_size} bytes of list")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
