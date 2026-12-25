"""Run with py -3 -B tools/test_v04.py -v."""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import v04
from extract_catalog import categories, registry


class Overlay(unittest.TestCase):
    def test_counts_and_sides(self):
        client, server = (v04.inventory(s) for s in v04.SIDES)
        self.assertEqual((len(client), len(server), len(client.keys() | server.keys())), (92, 88, 95))
        self.assertFalse(any(n.startswith("SimplyTooltips") for n in server))
        for name in client.keys() & server.keys():
            self.assertEqual(client[name], server[name])

    def test_bad_lock(self):
        for field, value in (("filename", "../escape.jar"), ("ids", ["minecolonies"]),
                             ("sha512", "0"), ("required", ["absent"]),
                             ("dependencies", [{"id": "missing", "side": "BOTH"}])):
            with self.subTest(field=field):
                lock = v04.read_json(v04.V04 / "versions.lock.json")
                lock["mods"][1][field] = value
                with patch.object(v04, "read_json", side_effect=[
                        v04.read_json(v04.ROOT / "versions.lock.json"), lock]):
                    with self.assertRaises(ValueError):
                        v04.inventory("server")

    def test_no_overwrite(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaisesRegex(ValueError, "unused"):
                v04.stage("client", Path(d), Path(d))
            with self.assertRaisesRegex(ValueError, "missing"):
                v04.check("client", Path(d))

    def test_only_registered_items(self):
        from collections import defaultdict
        tags = defaultdict(set, {"curios:ring": {"#mod:loop"},
                                 "mod:loop": {"#curios:ring", "mod:valid", "mod:ghost"}})
        labels, _ = categories(tags, {"mod:valid"})
        self.assertEqual(set(labels), {"mod:valid"})

    def test_missing_snapshot(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(FileNotFoundError):
                registry(Path(d) / "level.dat")


if __name__ == "__main__":
    unittest.main()
