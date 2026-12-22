#!/usr/bin/env python3
"""Write every built plugin as one compact, ready-to-install file.

usage: python3 tools/compact_plugins.py [out_dir]     (default: dist/install)

Run `mt-sdk build` first. Each <plugin>/dist/plugin.json is written to <out_dir>/<name>.json
with the whitespace taken out, where <name> is the plugin's "name". The device reads it the same
way; the file is less than half the size, so it fits the web page's install limit and needs less
memory while the device loads it.

Fails if a plugin has no valid name, two plugins share a name, or a file is still over the
install limit.
"""
import json
import pathlib
import re
import sys

INSTALL_MAX = 49152  # the device web page's largest plugin file (48 KB)
NAME = re.compile(r"^[A-Za-z0-9_-]{1,32}$")
SKIP = {".git", "node_modules", "tools", "api"}


def built(root, problems):
    """Every built plugin as (its dist/plugin.json, the parsed JSON, the compact file's bytes); what is
    wrong with one goes to problems, as "<file>: <why>"."""
    seen = {}
    for src in sorted(root.glob("*/*/dist/plugin.json")):
        if src.relative_to(root).parts[0] in SKIP or not (src.parent.parent / "plugin.mtp").exists():
            continue  # not a plugin folder, or a build left over from a removed plugin
        doc = json.loads(src.read_text(encoding="utf-8"))
        name = doc.get("name") if isinstance(doc, dict) else None
        rel = src.relative_to(root)
        if not isinstance(name, str) or not NAME.match(name):
            problems.append(f"{rel}: no valid plugin name")
            continue
        if name in seen:
            problems.append(f"{rel}: name {name} is also used by {seen[name]}")
            continue
        seen[name] = rel
        data = json.dumps(doc, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
        if len(data) > INSTALL_MAX:
            problems.append(f"{rel}: {name}.json is {len(data)} bytes, over the {INSTALL_MAX}-byte install limit")
            continue
        yield src, doc, data
    if not seen:
        problems.append("no built plugins found: run `mt-sdk build` first")


def main() -> int:
    root = pathlib.Path(__file__).resolve().parent.parent
    out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else root / "dist" / "install"
    out.mkdir(parents=True, exist_ok=True)
    problems = []
    for src, doc, data in built(root, problems):
        (out / f"{doc['name']}.json").write_bytes(data)
        print(f"{doc['name']}.json  {len(data):6d} bytes  (from {src.relative_to(root)}, {src.stat().st_size} bytes)")
    for problem in problems:
        print(f"::error::{problem}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
