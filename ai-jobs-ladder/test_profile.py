"""Tests for profile_data.path: a data file is used only when it matches its recorded hash.
Run from the post folder: python3 -m unittest test_profile"""
import hashlib
import os
import tempfile
import unittest
from unittest import mock

import profile_data

CONTENT = b"a,b\n1,2\n"


class PathTest(unittest.TestCase):
    def setUp(self) -> None:
        self.dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.dir.cleanup)

    def patched(self, files: dict) -> mock._patch:
        return mock.patch.multiple(profile_data, DATA=self.dir.name, FILES=files)

    def write(self, content: bytes) -> None:
        with open(os.path.join(self.dir.name, "f.csv"), "wb") as handle:
            handle.write(content)

    def test_matching_file_returns_its_path(self) -> None:
        self.write(CONTENT)
        with self.patched({"f": ("f.csv", hashlib.sha256(CONTENT).hexdigest())}):
            self.assertEqual(profile_data.path("f"), os.path.join(self.dir.name, "f.csv"))

    def test_changed_file_is_refused(self) -> None:
        self.write(b"a,b\n1,3\n")
        with self.patched({"f": ("f.csv", hashlib.sha256(CONTENT).hexdigest())}):
            with self.assertRaisesRegex(profile_data.DataMismatch, "expected"):
                profile_data.path("f")

    def test_missing_file_is_refused(self) -> None:
        with self.patched({"f": ("absent.csv", "0" * 64)}):
            with self.assertRaisesRegex(profile_data.DataMismatch, "missing"):
                profile_data.path("f")


class SidTest(unittest.TestCase):
    def test_sid_is_order_free(self) -> None:
        self.assertEqual(profile_data.sid(["b", "a"]), profile_data.sid(["a", "b"]))
        self.assertEqual(len(profile_data.sid(["b", "a"])), 12)


if __name__ == "__main__":
    unittest.main()
