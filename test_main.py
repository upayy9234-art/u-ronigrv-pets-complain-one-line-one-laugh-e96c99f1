"""Local checks for the judged one-line pet complaint."""

import tempfile
import unittest
from pathlib import Path

from main import ENTRY, MAX_CHARACTERS, render_entry, validate_entry, write_entry


class EntryTests(unittest.TestCase):
    def test_entry_is_the_selected_line(self) -> None:
        self.assertEqual(
            ENTRY,
            "You bought me a squeaky duck, then acted betrayed when I performed "
            "its entire personality at 3 a.m.",
        )

    def test_entry_is_one_nonblank_line(self) -> None:
        rendered = render_entry()
        self.assertTrue(rendered.strip())
        self.assertNotIn("\n", rendered)
        self.assertNotIn("\r", rendered)

    def test_entry_respects_character_limit(self) -> None:
        self.assertLessEqual(len(render_entry()), MAX_CHARACTERS)

    def test_entry_is_valid_utf8(self) -> None:
        encoded = render_entry().encode("utf-8")
        self.assertEqual(encoded.decode("utf-8"), render_entry())

    def test_validator_rejects_blank_text(self) -> None:
        with self.assertRaises(ValueError):
            validate_entry("   ")

    def test_validator_rejects_multiple_lines(self) -> None:
        with self.assertRaises(ValueError):
            validate_entry("first line\nsecond line")

    def test_validator_rejects_overlong_text(self) -> None:
        with self.assertRaises(ValueError):
            validate_entry("x" * (MAX_CHARACTERS + 1))

    def test_write_entry_creates_parent_directory(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            destination = Path(temporary_directory) / "nested" / "entry.txt"
            written = write_entry(destination)
            self.assertEqual(written, destination)
            self.assertEqual(destination.read_text(encoding="utf-8"), ENTRY)


if __name__ == "__main__":
    unittest.main()
