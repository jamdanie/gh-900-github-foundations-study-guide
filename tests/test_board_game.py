from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from scripts.board_game import load_items, play, ROUNDS


class BoardGameTests(unittest.TestCase):
    def session(self, answers, rows=None, rounds=ROUNDS, retry=False):
        output = StringIO()
        with patch("builtins.input", side_effect=answers), redirect_stdout(output):
            play(rows or load_items(), rounds, retry=retry)
        return output.getvalue()

    def test_worked_examples_and_empty_view(self):
        result = self.session(["2 1", "2", "1 2 3", "none", "2 3", "4"])
        self.assertIn("Finished. 6/6 correct.", result)

    def test_wrong_guess_explains_missing_and_extra_items(self):
        result = self.session(["4", "q"])
        self.assertIn("Remove 4 (Add banner) because label is design", result)
        self.assertIn("Include 1 (Explain rack diagram)", result)
        self.assertIn("Include 2 (Correct caption)", result)
        self.assertIn("Stopped. 0/1", result)

    def test_invalid_input_and_end_of_input_do_not_score(self):
        result = self.session(["", "5", "none 1", EOFError()])
        self.assertIn("Stopped. 0/0", result)

    def test_reordered_rows_change_the_answer(self):
        result = self.session(["3 4"], load_items()[::-1], ROUNDS[:1])
        self.assertIn("Finished. 1/1", result)

    def test_incomplete_dataset_reports_error(self):
        with TemporaryDirectory() as d:
            path = Path(d) / "items.csv"
            path.write_text("Title,Label,Status\nMissing status,bug,\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "status"):
                load_items(path)

    def test_review_repeats_only_misses_and_stops_after_one_retry(self):
        output = self.session(["1 2", "none", "4"], rounds=ROUNDS[:2], retry=True)
        self.assertIn("Finished. 1/2", output)
        self.assertIn("Finished. 0/1", output)
        self.assertEqual(output.count("Review round."), 1)
        self.assertEqual(output.count("Filter:"), 3)

    def test_quit_and_perfect_sessions_skip_review(self):
        for answers in (["4", "q"], ["1 2", "2"]):
            output = self.session(answers, rounds=ROUNDS[:2], retry=True)
            self.assertNotIn("Review round.", output)
