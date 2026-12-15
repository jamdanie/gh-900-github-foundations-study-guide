"""Run the published lab command blocks, including the expected refusal."""
import os
from pathlib import Path
import re
import shutil
import subprocess
from tempfile import TemporaryDirectory
import unittest


LAB = Path(__file__).resolve().parents[1] / "practice/remote-lab"


def blocks(step):
    page, = LAB.glob(f"{step:02}-*.md")
    return re.findall(r"```sh\n(.*?)```", page.read_text(encoding="utf-8"), re.S)


@unittest.skipUnless(shutil.which("bash") and shutil.which("git"), "Needs Bash and Git")
class WalkthroughTests(unittest.TestCase):
    def test_published_steps_and_divergence(self):
        init, first = blocks(1)
        diverge, combine = blocks(6)
        script = "\n".join([
            "set -eu", init, 'echo "State: connected" > report.txt', first,
            *blocks(2), 'echo "State: disconnected" > report.txt', *blocks(3), *blocks(4),
            'test "$(cat report.txt)" = "State: connected"',
            'test "$(git show origin/main:report.txt)" = "State: disconnected"',
            *blocks(5), 'test "$(cat report.txt)" = "State: disconnected"',
            'set +e', diverge, 'result=$?', 'set -e', 'test "$result" -ne 0',
            'test "$(git rev-list --left-right --count HEAD...origin/main)" = "1\t1"',
            combine, 'test "$(git rev-parse HEAD^2)" = "$(git rev-parse origin/main)"',
            'test -z "$(git status --short)"',
        ])
        env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull,
                   GIT_ALLOW_PROTOCOL="file", GIT_AUTHOR_NAME="Student",
                   GIT_COMMITTER_NAME="Student", GIT_AUTHOR_EMAIL="student@example.invalid",
                   GIT_COMMITTER_EMAIL="student@example.invalid")
        with TemporaryDirectory() as folder:
            result = subprocess.run(["bash", "-c", script], env=env, cwd=folder,
                                    text=True, capture_output=True, timeout=20)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("Check the caption", result.stdout)
        self.assertIn("Compare the diagram", result.stdout)
