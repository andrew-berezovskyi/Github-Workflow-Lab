import hashlib
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from scripts.check_text import check_text
from scripts.sha256_file import sha256_file


ROOT = Path(__file__).resolve().parents[1]


class UtilityTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / "sample.txt"

    def test_clean_text(self):
        self.path.write_bytes(b"Hello\r\nWorld\r\n")
        self.assertEqual(check_text(self.path), [])

    def test_conflict_whitespace_and_newline(self):
        self.path.write_bytes(b"<<<<<<< HEAD\nhello \n>>>>>>> branch")
        problems = check_text(self.path)
        self.assertEqual(len(problems), 4)
        self.assertIn("merge conflict marker", problems[0])
        self.assertIn("trailing whitespace", problems[1])
        self.assertIn("missing final newline", problems[-1])

    def test_missing_file(self):
        self.assertTrue(check_text(self.path))

    def test_binary_checksum(self):
        data = b"\x00\xff" * (600 * 1024)
        self.path.write_bytes(data)
        self.assertEqual(sha256_file(self.path), hashlib.sha256(data).hexdigest())

    def test_checksum_mismatch_exit_code(self):
        self.path.write_bytes(b"hello")
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts/sha256_file.py"), str(self.path),
             "--expect", "0" * 64],
            capture_output=True, text=True, check=False,
        )
        self.assertEqual(result.returncode, 1)
        self.assertIn("mismatch", result.stderr)


if __name__ == "__main__":
    unittest.main()
