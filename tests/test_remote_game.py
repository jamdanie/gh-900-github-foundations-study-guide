import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

GAME = Path(__file__).resolve().parents[1] / "scripts/remote_game.py"


@unittest.skipUnless(shutil.which("git"), "Requires Git")
class RemoteGameTests(unittest.TestCase):
    def session(self, answers, *options):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            sentinel = root / "report.txt"
            sentinel.write_text("Keep me")
            env = dict(os.environ, TMPDIR=folder, TEMP=folder, TMP=folder,
                       GIT_DIR=str(root / "invalid"), GIT_WORK_TREE=folder)
            result = subprocess.run([sys.executable, str(GAME), *options],
                                    input=answers, cwd=root, env=env, text=True,
                                    capture_output=True, timeout=20)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(list(root.iterdir()), [sentinel])
            self.assertEqual(sentinel.read_text(), "Keep me")
            return result.stdout

    def test_fetch_and_integration_differ(self):
        output = self.session("", "--demo")
        self.assertIn("C Disconnected | D Connected", output)
        self.assertIn("C Disconnected | D Disconnected", output)
        self.assertEqual(output.count("Changed "), 4)
        self.assertNotIn("Which one changes?", output)

    def test_scoring_and_invalid_input(self):
        output = self.session("AB\na\nb\nd\nd\n")
        self.assertIn("Finished. 3/4 correct.", output)
        self.assertIn("Changed C", output)

    def test_early_exit_and_eof_clean_up(self):
        for answers in ("q\n", ""):
            self.assertIn("Stopped. 0/0", self.session(answers))

    def test_shuffled_feedback_matches_displayed_locations(self):
        output = self.session("", "--shuffle", "--demo")
        legend = output.splitlines()[1].split(" | ")
        changes = [line.split()[1] for line in output.splitlines() if line.startswith("Changed ")]
        self.assertEqual(changes, [location[0] for location in legend])
