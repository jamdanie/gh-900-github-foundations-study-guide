"""Run the published shell blocks in order and inspect the actual snapshots."""
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import unittest


LAB = Path(__file__).resolve().parents[1] / "labs" / "15-compare-branches.md"


@unittest.skipUnless(shutil.which("git") and shutil.which("bash"), "Requires Git and Bash")
class BranchComparison(unittest.TestCase):
    def test_schedule_survives_merge(self):
        blocks = re.findall(r"```sh\n(.*?)```", LAB.read_text(encoding="utf-8"), re.S)
        init, setup, tips, proposal, merge = blocks
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1")

            def run(commands, folder):
                return subprocess.run(
                    ["bash", "-ec", commands], cwd=folder, env=env,
                    stdout=subprocess.PIPE, text=True, check=True
                ).stdout

            run(init, tmp)
            repo = Path(tmp) / "gh900-comparison"
            run(setup, repo)
            self.assertEqual(run(tips, repo).splitlines(), ["M\tquiz.txt", "D\tschedule.txt"])
            diff = run(proposal, repo)
            self.assertEqual(diff.splitlines()[0], "M\tquiz.txt")
            self.assertNotIn("schedule.txt", diff)
            self.assertIn("+Send commits with git push.", diff)
            reverse = run("git diff --name-status fix-answer...main", repo)
            self.assertEqual(reverse.strip(), "A\tschedule.txt")
            result = run(merge, repo)
            self.assertTrue(result.endswith("Send commits with git push.\nMeet on Thursday.\n"))
            self.assertEqual(run("git status --porcelain", repo), "")
