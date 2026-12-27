#!/usr/bin/env python3
"""Tests of plugin_index.py, on made-up plugins and on the ones in this repository.

usage: python3 tools/test_plugin_index.py     (the last test needs `mt-sdk build`; it says so if not)
"""
import contextlib
import io
import json
import pathlib
import sys
import tempfile
import unittest

import plugin_index as pi

MANIFESTS = {
    "2.1.0-rc.4": (["get_arousal", "set_motor_speed"], ["speed_change", "connect"]),
    "2.1.0-rc.10": (["get_arousal", "set_motor_speed", "get_denial_count"], ["speed_change", "connect", "lock_changed"]),
    "2.1.3": (["get_arousal", "set_motor_speed", "get_denial_count", "set_motor_scale"], ["speed_change", "connect", "lock_changed", "user_stop"]),
}


def plugin(**more):
    doc = {"name": "toy", "display_name": "A Toy", "version": "1.2.0", "type": "ble_driver", "description": "Drives a toy",
           "author": "Someone", "platforms": ["eom3k >= 2.0.2"], "permissions": ["ble:write"],
           "functions": {}, "events": {"speed_change": {"actions": [{"@send": []}]}}}
    doc.update(more)
    return doc


class Repo(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = pathlib.Path(self.tmp.name) / "repo"
        (self.root / "api").mkdir(parents=True)
        for version, (functions, events) in MANIFESTS.items():
            # "version" inside is a git description in one real manifest: the file name counts.
            (self.root / "api" / f"eom3k-{version}.json").write_text(json.dumps(
                {"version": "2.1.0-rc.6-8-g52152767", "functions": [{"name": n} for n in functions], "events": [{"name": n} for n in events]}))
        self.n = 0

    def add(self, folder, doc, listing='{"list": true, "warning": ""}'):
        d = self.root / folder
        (d / "dist").mkdir(parents=True)
        (d / "plugin.mtp").write_text("")
        (d / "dist" / "plugin.json").write_text(json.dumps(doc, indent=2))
        if listing is not None:
            (d / "listing.json").write_text(listing)

    def build(self, program=None):
        self.n += 1
        self.out = pathlib.Path(self.tmp.name) / f"site{self.n}"
        with contextlib.redirect_stdout(io.StringIO()):
            return pi.build(self.root, self.out, program)

    def firmware(self, **more):
        return pi.firmware_needed(plugin(**more), pi.api_manifests(self.root))

    # ---- the list ----

    def test_entry(self):
        self.add("drivers/toy", plugin(), '{"list": true, "warning": "Untested on real hardware."}')
        [p] = self.build()
        self.assertEqual({k: p[k] for k in ("name", "title", "version", "group", "warning", "firmware", "file", "path", "permissions")}, {
            "name": "toy", "title": "A Toy", "version": "1.2.0", "group": "Bluetooth toys", "warning": "Untested on real hardware.",
            "firmware": "2.0.2", "file": "toy.json", "path": "drivers/toy", "permissions": ["ble:write"]})
        data = (self.out / "toy.json").read_bytes()
        self.assertEqual(len(data), p["size"])
        self.assertNotIn(b"\n", data)

    def test_device_list(self):
        self.add("drivers/toy", plugin(), '{"list": true, "warning": "Hot."}')
        self.add("features/calm", plugin(name="calm", type="feature", version="0.1.0-rc.1", permissions=[]))
        toy, calm = self.build()
        self.assertEqual((self.out / "device.txt").read_text(), "eom-plugins 1\n"
            f"toy\t1.2.0\t2.0.2\t{toy['size']}\t{toy['crc32']:08x}\t{toy['warning_id']}\t[\"ble:write\"]\n"
            f"calm\t0.1.0-rc.1\t2.0.2\t{calm['size']}\t{calm['crc32']:08x}\t\t[]\nend 2\n")

    def test_check_device_list(self):
        self.site()
        good = (self.out / "device.txt").read_text()
        for text in (good.replace("1.2.0", "1.3.0"), good[:-6], good + "\n", ""):
            (self.out / "device.txt").write_text(text)
            self.refused("device.txt is not the one")
        (self.out / "device.txt").unlink()
        self.refused("device.txt is not the one")

    def test_crc32_is_the_common_one(self):
        # pluginInstall's CRC-32 of "123456789" is 0xCBF43926 (zlib's): the list uses the same.
        self.assertEqual(pi.zlib.crc32(b"123456789"), 0xCBF43926)

    def test_groups_and_order(self):
        self.add("features/b", plugin(name="b", display_name="b", type="feature"))
        self.add("features/a", plugin(name="a", display_name="C", type="feature"))
        self.add("drivers/lock", plugin(name="lock", type="feature"))
        self.add("drivers/toy", plugin())
        self.assertEqual([(p["group"], p["name"]) for p in self.build()], [
            ("Bluetooth toys", "toy"), ("Other hardware", "lock"), ("Features", "b"), ("Features", "a")])

    def test_not_listed(self):
        self.add("drivers/toy", plugin())
        self.add("features/smoke", plugin(name="smoke"), '{"list": false, "warning": ""}')
        self.assertEqual([p["name"] for p in self.build()], ["toy"])
        self.assertFalse((self.out / "smoke.json").exists())

    # ---- memory ----

    def program(self, body):
        path = pathlib.Path(self.tmp.name) / "measure"
        path.write_text(f"#!{sys.executable}\nimport sys\n{body}\n")
        path.chmod(0o755)
        return path

    def test_memory_is_optional(self):
        self.add("drivers/toy", plugin())
        self.assertNotIn("memory", self.build()[0])
        self.assertNotIn("memory", pi.check(self.out)[0])

    def test_memory(self):
        self.add("drivers/toy", plugin())
        self.add("features/calm", plugin(name="calm", type="feature"))
        toy, calm = self.build(self.program("for i, f in enumerate(sys.argv[1:]): print(1000 + i, 200 * i, f)"))
        self.assertEqual([toy["memory"], calm["memory"]], [{"data": 1000, "code": 0}, {"data": 1001, "code": 200}])
        self.assertEqual(pi.check(self.out)[0]["memory"], toy["memory"])
        self.assertNotIn("1000", (self.out / "device.txt").read_text())

    def test_memory_not_measured(self):
        self.add("drivers/toy", plugin())
        for body in ("print('no such plugin', file=sys.stderr); sys.exit(1)", "pass", "print(1, 2, 'other.json')", "print(0, 0, sys.argv[1])"):
            with self.subTest(body), self.assertRaisesRegex(pi.ListError, "memory"):
                self.build(self.program(body))

    def test_check_memory(self):
        for bad in (None, 5, [], {}, {"data": 1}, {"data": 0, "code": 0}, {"data": "1", "code": 0}, {"data": True, "code": 0},
                    {"data": 1, "code": -1}, {"data": 1.5, "code": 0}, {"data": 262145, "code": 0}, {"data": 1, "code": 0, "x": 0}):
            with self.subTest(bad):
                self.setUp()
                self.site()
                self.edit(memory=bad)
                self.refused('"memory"')

    # ---- what fails the build ----

    def fails(self, pattern):
        with self.assertRaisesRegex(pi.ListError, pattern):
            self.build()

    def test_no_listing_file(self):
        self.add("drivers/toy", plugin(), None)
        self.fails("drivers/toy: no listing.json")

    def test_bad_listing_files(self):
        for i, text in enumerate(('{"list": true}', '{"list": "yes", "warning": ""}', '{"list": true, "warning": null}', "[]", "{", '{"list": true, "warning": "", "tested": true}')):
            with self.subTest(text):
                self.setUp()
                self.add("drivers/toy", plugin(), text)
                self.fails("listing.json")

    def test_a_member_twice(self):
        # The device reads the first "permissions", whatever its letter case; most readers the last.
        text = json.dumps(plugin(permissions=["ble:write"]))
        for more in ('"permissions": ["net:http"]', '"Permissions": ["net:http"]', '"\\u0070ermissions": ["net:http"]', '"permissions\\u0000z": ["net:http"]', '"Version": "9.9.9"', '"note": 1, "note": 2', '"config": {"a": {"x": 1, "x": 2}}'):
            for where in ("first", "last"):
                with self.subTest(more, where=where):
                    self.setUp()
                    self.add("drivers/toy", plugin())
                    both = "{" + more + ", " + text[1:] if where == "first" else text[:-1] + ", " + more + "}"
                    (self.root / "drivers/toy/dist/plugin.json").write_text(both)
                    self.fails("twice|other names")
        # Harmless: inside another member.
        self.setUp()
        self.add("drivers/toy", plugin(config={"permissions": {"type": "bool", "default": True}, "Name": {"type": "int", "default": 1}}))
        self.assertEqual(self.build()[0]["permissions"], ["ble:write"])

    def test_check_a_member_twice(self):
        self.site()
        data = (self.out / "toy.json").read_bytes()[:-1] + b',"Permissions":["net:http"]}'
        (self.out / "toy.json").write_bytes(data)
        self.edit(size=len(data), crc32=pi.zlib.crc32(data), sha256=pi.hashlib.sha256(data).hexdigest())
        self.refused("its file: members with other names")

    def test_warning_number(self):
        self.add("drivers/toy", plugin(warning_id="ffffffff"), '{"list": true, "warning": "Untested on real hardware."}')
        self.add("drivers/calm", plugin(name="calm"))
        plugins = {p["name"]: p for p in self.build()}
        file = json.loads((self.out / "toy.json").read_text())
        self.assertRegex(file["warning_id"], "^[0-9a-f]{8}$")
        self.assertNotEqual(file["warning_id"], "ffffffff")
        self.assertEqual(plugins["toy"]["warning_id"], file["warning_id"])
        self.assertEqual(list(file)[:4], ["name", "display_name", "version", "warning_id"])
        self.assertEqual((plugins["calm"]["warning_id"], json.loads((self.out / "calm.json").read_text())["warning_id"]), ("", ""))
        self.edit(warning="Another one.")
        self.refused('"warning_id"')

    def test_bad_texts(self):
        for more in ({"version": "1.2"}, {"version": None}, {"version": "1.2.3-"}, {"version": "1.2.3-a..b"}, {"version": "1.2.3-12345678901234567890"}, {"permissions": ["net"]}, {"permissions": ["a:\tb"]}, {"permissions": ["a:b"] * 60}, {"description": "two\nlines"}, {"description": "‮evil"}, {"description": "x" * 301}, {"platforms": ["@eom"]}, {"platforms": None}):
            with self.subTest(more):
                self.setUp()
                self.add("drivers/toy", plugin(**more))
                self.fails("drivers/toy: ")

    def test_no_plugins(self):
        self.fails("no built plugins")

    def test_output_folder_in_use(self):
        self.add("drivers/toy", plugin())
        self.build()
        self.n -= 1
        self.fails("not empty")

    # ---- the oldest firmware ----

    def test_declared(self):
        self.assertEqual(self.firmware(platforms=["file:../../api/eom3k-2.1.0-rc.4.json"]), "2.1.0-rc.4")
        self.assertEqual(self.firmware(platforms=["eom3k ~> 2.1.0"]), "2.1.0")
        self.assertEqual(self.firmware(platforms=["m1k >= 1.0.0", "eom3k >= 2.1.1", "eom3k >= 2.0.2"]), "2.0.2")

    def test_a_newer_function_raises_it(self):
        used = {"go": {"actions": [{"if": {"eq": [1, 1], "then": [{"set_motor_scale": [50]}]}}]}}
        self.assertEqual(self.firmware(platforms=["file:../../api/eom3k-2.1.0-rc.4.json"], functions=used), "2.1.3")
        self.assertEqual(self.firmware(functions={"go": {"actions": [{"get_denial_count": []}]}}), "2.1.0-rc.10")

    def test_a_newer_event_raises_it(self):
        self.assertEqual(self.firmware(events={"user_stop": {"actions": []}}), "2.1.3")

    def test_a_newer_declaration_stays(self):
        self.assertEqual(self.firmware(platforms=["eom3k >= 2.1.4"], events={"user_stop": {}}), "2.1.4")

    def test_what_every_manifest_has_does_not_raise_it(self):
        self.assertEqual(self.firmware(functions={"go": {"actions": [{"get_arousal": []}, {"@go": []}]}}), "2.0.2")

    def test_version_order(self):
        order = ["2.0.9", "2.1.0-dev.3", "2.1.0-rc.4", "2.1.0-rc.10", "2.1.0", "2.1.3", "2.1.10"]
        self.assertEqual(sorted(reversed(order), key=pi.version_key), order)

    # ---- check, on what is about to be published ----

    def site(self):
        self.add("drivers/toy", plugin())
        self.build()
        return self.out

    def refused(self, pattern):
        with self.assertRaisesRegex(pi.ListError, pattern):
            pi.check(self.out)

    def edit(self, **more):
        index = json.loads((self.out / "index.json").read_text())
        index["plugins"][0].update(more)
        (self.out / "index.json").write_text(json.dumps(index))

    def test_check_accepts_a_build(self):
        self.assertEqual(len(pi.check(self.site())), 1)

    def test_check_foreign_files(self):
        self.site()
        (self.out / "phone").mkdir()
        (self.out / "phone" / "index.html").write_text("<script>")
        self.refused("phone/index.html: does not belong")

    def test_check_links(self):
        self.site()
        (self.out / "version.txt").symlink_to("/etc/hosts")
        self.refused("version.txt: does not belong")

    def test_check_changed_file(self):
        self.site()
        data = bytearray((self.out / "toy.json").read_bytes())
        data[20] ^= 1
        (self.out / "toy.json").write_bytes(data)
        self.refused("not the one the list describes")

    def test_check_edited_list(self):
        for more, why in (({"file": "../toy.json"}, '"file"'), ({"path": "../../else"}, '"path"'), ({"size": 0}, '"size"'), ({"size": 49153}, '"size"'),
                          ({"permissions": []}, "permissions"), ({"version": "9.9.9"}, "version"), ({"crc32": True}, '"crc32"'), ({"name": "a/b", "file": "a/b.json"}, "name")):
            with self.subTest(more):
                self.setUp()
                self.site()
                self.edit(**more)
                self.refused(why)

    def test_check_empty_or_broken(self):
        self.site()
        for text, why in (('{"format": 1, "plugins": []}', "0 plugins"), ("<html>", "index.json"), ('{"format": 2, "plugins": []}', "format"), ("[]", "format")):
            with self.subTest(text):
                (self.out / "index.json").write_text(text)
                self.refused(why)

    def test_check_listed_twice(self):
        self.site()
        index = json.loads((self.out / "index.json").read_text())
        index["plugins"] *= 2
        (self.out / "index.json").write_text(json.dumps(index))
        self.refused("listed twice")


class ThisRepository(unittest.TestCase):
    def test_its_plugins(self):
        if not list(pi.ROOT.glob("*/*/dist/plugin.json")):
            self.skipTest("no built plugins: run `mt-sdk build` first")
        with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stdout(io.StringIO()):
            plugins = {p["name"]: p for p in pi.build(pi.ROOT, pathlib.Path(tmp) / "site")}
        readme = (pi.ROOT / "README.md").read_text(encoding="utf-8")
        for name in plugins:
            self.assertIn(f"/plugins-latest/{name}.json)", readme, f"{name} is in the list but not in the README's tables")
        # The ones that nobody has tried say so before they are installed.
        for name in ("m1k-driver", "seriouskit-pulse"):
            self.assertRegex(plugins[name]["warning"], r"(?i)untested|not yet tried")
        # It uses the user_stop event, which came with 2.1.3: the list names the test version that has it.
        self.assertEqual(plugins["coyote-driver"]["firmware"], pi.FIRST_BUILD.get("2.1.3", "2.1.3"))


if __name__ == "__main__":
    unittest.main(verbosity=1, argv=sys.argv)
