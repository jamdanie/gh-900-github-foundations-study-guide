from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from shutil import which
import subprocess
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from scripts.staging_game import play, STATES, status_code


class StagingGameTests(unittest.TestCase):
    @unittest.skipUnless(which("git"), "Git is needed for the reference comparison")
    def test_every_prediction_matches_real_git(self):
        with TemporaryDirectory() as folder:
            def git(*args):
                return subprocess.check_output(
                    ["git", "-c", "user.name=Lab", "-c", "user.email=lab@example.invalid",
                     "-c", "commit.gpgsign=false", *args], cwd=folder, text=True)
            git("init", "-q")
            file = Path(folder) / "report.txt"
            for head, index, working in STATES:
                with self.subTest(head=head, index=index, working=working):
                    file.write_text(head + "\n")
                    git("add", "report.txt")
                    git("commit", "-q", "--allow-empty", "-m", "Set baseline")
                    file.write_text(index + "\n")
                    git("add", "report.txt")
                    file.write_text(working + "\n")
                    actual = git("status", "--short", "--", "report.txt")
                    self.assertEqual(status_code(head, index, working), actual[:2] or "  ")

    def test_reversed_edit_explains_both_differences(self):
        out = StringIO()
        with patch("builtins.input", side_effect=["x", "a"]), redirect_stdout(out):
            play([("Online", "Offline", "Online")])
        self.assertIn("MM report.txt", out.getvalue())
        self.assertIn("git diff: Offline -> Online", out.getvalue())
        self.assertIn("Result: 0/1", out.getvalue())

    def test_quit_skips_remaining_cases(self):
        out = StringIO()
        with patch("builtins.input", side_effect=["b", "q"]), redirect_stdout(out):
            play(STATES)
        self.assertIn("Result: 1/1", out.getvalue())
