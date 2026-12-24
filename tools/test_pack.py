"""Regression tests for common collaboration mistakes. No network or game required."""
import unittest
from unittest.mock import patch

import pack


class PackTests(unittest.TestCase):
    def setUp(self):
        self.lock = pack.read_json(pack.ROOT / "versions.lock.json")

    def test_reject_duplicate_mod(self):
        self.lock["mods"].append(self.lock["mods"][0])
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            pack.validate_lock(self.lock)

    def test_reject_missing_dependency(self):
        self.lock["mods"][0]["required"].append("missing")
        with self.assertRaisesRegex(ValueError, "needs"):
            pack.validate_lock(self.lock)

    def test_reject_path_escape_and_unknown_host(self):
        row = self.lock["mods"][0]
        row["downloads"] = ["https://example.com/test.jar"]
        with self.assertRaisesRegex(ValueError, "Unexpected download"):
            pack.validate_lock(self.lock)
        row["path"] = "mods/../test.jar"
        with self.assertRaisesRegex(ValueError, "test.jar"):
            pack.validate_lock(self.lock)

    def test_reject_duplicate_json_key(self):
        with self.assertRaisesRegex(ValueError, "Duplicate JSON key"):
            pack.unique_object([("title", "A"), ("title", "B")])

    def test_reject_progression_cycle(self):
        read = pack.read_json

        def cycle(path):
            value = read(path)
            if path.name == "kitchen.json":
                value["parent"] = "wintertown:kitchen"
            return value

        with patch.object(pack, "read_json", cycle), self.assertRaisesRegex(ValueError, "cycle"):
            pack.validate_content()


if __name__ == "__main__":
    unittest.main()
