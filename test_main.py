"""Regression tests for the shower-drain push line.

These tests exist so a later edit cannot quietly swap,
truncate, or re-wrap the excuse that won the tournament.
They cover the words themselves, the contest limits,
and the file the program promises to leave behind.
"""

import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import main


EXPECTED_PUSH_LINE = (
    "Sorry — I wrote you a perfect reply in the shower and, like all "
    "my best ideas, it went straight down the drain."
)


class PushLineWordingTests(unittest.TestCase):
    """The exact sentence is the deliverable; guard every word."""

    def test_line_matches_the_tournament_winner_exactly(self):
        self.assertEqual(main.LINE, EXPECTED_PUSH_LINE)

    def test_apology_opens_the_sentence_without_hedging(self):
        self.assertTrue(main.LINE.startswith("Sorry — "))

    def test_shower_scene_is_present_for_the_setup(self):
        self.assertIn("perfect reply in the shower", main.LINE)

    def test_drain_punchline_closes_the_sentence(self):
        self.assertTrue(main.LINE.endswith("down the drain."))

    def test_best_ideas_bridge_connects_setup_to_punchline(self):
        self.assertIn("like all my best ideas", main.LINE)


class PushLineShapeTests(unittest.TestCase):
    """Contest gates: one line, comfortably under the cap."""

    def test_character_count_is_exactly_one_hundred_eleven(self):
        self.assertEqual(len(main.LINE), 111)

    def test_length_respects_the_one_sixty_character_gate(self):
        self.assertLessEqual(len(main.LINE), main.MAX_CHARS)
        self.assertEqual(main.MAX_CHARS, 160)

    def test_no_embedded_newline_splits_the_excuse(self):
        self.assertNotIn("\n", main.LINE)
        self.assertNotIn("\r", main.LINE)

    def test_no_leading_or_trailing_whitespace_hides_anywhere(self):
        self.assertEqual(main.LINE, main.LINE.strip())

    def test_single_sentence_ends_with_one_full_stop(self):
        self.assertEqual(main.LINE.count("."), 1)


class PushLineOutputTests(unittest.TestCase):
    """Running the program must write the promised file."""

    def test_main_writes_line_plus_newline_to_override_dir(self):
        with tempfile.TemporaryDirectory() as scratch:
            with mock.patch.dict(os.environ, {"MAKEFUN_OUTPUT_DIR": scratch}):
                main.main()
            written = Path(scratch, "entry.txt").read_text(encoding="utf-8")
        self.assertEqual(written, EXPECTED_PUSH_LINE + "\n")

    def test_written_file_holds_exactly_one_nonempty_line(self):
        with tempfile.TemporaryDirectory() as scratch:
            with mock.patch.dict(os.environ, {"MAKEFUN_OUTPUT_DIR": scratch}):
                main.main()
            rows = Path(scratch, "entry.txt").read_text(encoding="utf-8").splitlines()
        self.assertEqual(rows, [EXPECTED_PUSH_LINE])

    def test_repeated_runs_are_deterministic(self):
        with tempfile.TemporaryDirectory() as scratch:
            with mock.patch.dict(os.environ, {"MAKEFUN_OUTPUT_DIR": scratch}):
                main.main()
                first = Path(scratch, "entry.txt").read_bytes()
                main.main()
                second = Path(scratch, "entry.txt").read_bytes()
        self.assertEqual(first, second)


if __name__ == "__main__":
    unittest.main()
