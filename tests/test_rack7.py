from contextlib import redirect_stdout
from io import StringIO
import unittest
from unittest.mock import patch

from scripts import rack7


class RackTests(unittest.TestCase):
    def play(self, args, replies):
        output = StringIO()
        with patch("builtins.input", side_effect=replies), redirect_stdout(output):
            rack7.main(args)
        return output.getvalue()

    def test_every_chapter_plays(self):
        output = self.play([], ["", "", "y"] * 7)
        self.assertEqual(output.count("Case "), 7)
        self.assertIn("Finished.", output)
        self.assertNotIn("<summary>", output)
        self.assertNotIn("## Key terms", output)

    def test_keep_order_and_retry_only_marked_cases(self):
        output = self.play(["5", "2", "5", "1"], ["", "", "R", "", "", "y", "", "", "r"])
        self.assertEqual(output.count("Case "), 3)
        self.assertIn("python scripts/rack7.py 5 1", output)

    def test_quit_before_answer(self):
        output = self.play(["3", "7"], [EOFError()])
        self.assertIn("rack7.py 3 7", output)
        self.assertNotIn("The edit changed two things", output)

    def test_stop_midway_preserves_review_and_unfinished(self):
        output = self.play(["1", "4", "6"], ["", "", "r", "", "q"])
        self.assertIn("rack7.py 1 4 6", output)
        self.assertNotIn("Two outdated files", output)

    def test_out_of_range(self):
        with self.assertRaises(SystemExit), patch("sys.stderr", new=StringIO()):
            rack7.main(["0"])
