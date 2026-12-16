"""Exercise the visible-but-incomplete draft case independently of a live run."""
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from freeze import freeze


class HandoffTest(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.source = Path(folder.name) / "draft.md"
        self.copy = self.source.with_name("frozen.md")
        self.source.write_text("visible")

    def test_missing_or_incomplete_receipt(self):
        for role, end in [("yr5a", "a"), ("yr5synth", ""), ("yr5synth", "b")]:
            with self.assertRaises(ValueError):
                freeze([dict(group="production", role=role, end=end)], self.source, self.copy)
            self.assertFalse(self.copy.exists())

    def test_completed_copy_is_stable(self):
        rows = [dict(group="production", role="yr5" + role, end="a")
                for role in ["plan", *"abcde", "synth"]]
        self.source.write_text("finished")
        digest = freeze(rows, self.source, self.copy)
        self.source.write_text("later change")
        self.assertEqual(digest, sha256(b"finished").hexdigest())
        self.assertEqual(self.copy.read_text(), "finished")
        with self.assertRaises(FileExistsError):
            freeze(rows, self.source, self.copy)


if __name__ == "__main__":
    unittest.main()
