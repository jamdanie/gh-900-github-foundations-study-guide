"""Predict which copies change, then watch Git perform each operation locally."""
import argparse
import os
import random
from pathlib import Path
import subprocess
import tempfile


def git(folder, *args):
    # Ignore inherited repository pointers, hooks, identity and URL rewrites.
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull,
               GIT_ALLOW_PROTOCOL="file", GIT_TERMINAL_PROMPT="0")
    return subprocess.run(
        ["git", "-c", "user.name=Practice", "-c", "user.email=practice@example.invalid",
         *args], cwd=folder, env=env, text=True, capture_output=True, check=True
    ).stdout.strip()


def record(repo, text):
    (repo / "report.txt").write_text(text + "\n", encoding="utf-8")
    git(repo, "add", "report.txt")
    git(repo, "commit", "-qm", text)


def snapshot(root):
    reader = root / "reader"
    return (
        git(root / "writer", "show", "main:report.txt"),
        git(root / "shared.git", "show", "main:report.txt"),
        git(reader, "show", "origin/main:report.txt"),
        (reader / "report.txt").read_text(encoding="utf-8").strip(),
    )


def setup(root):
    git(root, "init", "--bare", "-b", "main", "shared.git")
    git(root, "clone", "shared.git", "writer")
    # Older Git versions can pick a different initial branch on an empty clone.
    git(root / "writer", "symbolic-ref", "HEAD", "refs/heads/main")
    record(root / "writer", "Connected")
    git(root / "writer", "push", "origin", "main")
    git(root, "clone", "shared.git", "reader")


def play(root, demo=False, shuffle=False):
    setup(root)
    writer, reader = root / "writer", root / "reader"
    steps = [
        ("Writer commits Disconnected", lambda: record(writer, "Disconnected"),
         "A commit records the staged report in the writer's history."),
        ("Writer runs git push origin main", lambda: git(writer, "push", "origin", "main"),
         "The shared branch advances. Reader has yet to contact it."),
        ("Reader runs git fetch origin", lambda: git(reader, "fetch", "origin"),
         "Reader learns the new remote version while keeping its open file."),
        ("Reader runs git merge --ff-only origin/main",
         lambda: git(reader, "merge", "--ff-only", "origin/main"),
         "Reader advances its clean branch and updates the working file."),
    ]
    print("Fictional connection reports. All three repositories are temporary and local.")
    names = ["writer/main", "shared/main", "reader's origin/main", "reader's working file"]
    keys = list("ABCD")
    if shuffle:
        random.shuffle(keys)
    print(" | ".join(f"{k} {name}" for k, name in zip(keys, names)))
    before = snapshot(root)
    print("Initial report in all four locations:", before[0])
    score = answered = 0
    for action, operation, why in steps:
        print("\n" + action)
        if not demo:
            while True:
                try:
                    answer = input("Which one changes? A-D or Q: ").strip().upper()
                except (EOFError, KeyboardInterrupt):
                    answer = "Q"
                if answer == "Q":
                    print(f"Stopped. {score}/{answered} correct.")
                    return
                if answer in ("A", "B", "C", "D"):
                    break
                print("Choose A, B, C, D or Q.")
        operation()
        after = snapshot(root)
        changed = [k for k, old, new in zip(keys, before, after) if old != new]
        if len(changed) != 1:
            raise ValueError("Unexpected Git result. Restart in a fresh session.")
        if not demo:
            answered += 1
            score += int(answer == changed[0])
            print("Correct." if answer == changed[0] else "Check the changed location.")
        print("Changed", changed[0], "|", why)
        print(" | ".join(f"{key} {text}" for key, text in zip(keys, after)))
        before = after
    if not demo:
        print(f"Finished. {score}/{answered} correct.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--demo", action="store_true", help="Show all transitions without prompts")
    parser.add_argument("--shuffle", action="store_true", help="Randomly assign the four location letters")
    args = parser.parse_args()
    try:
        with tempfile.TemporaryDirectory(prefix="gh900-") as folder:
            play(Path(folder), args.demo, args.shuffle)
    except subprocess.CalledProcessError as exc:
        parser.error("Git could not complete the exercise. " + exc.stderr.strip())
    except (OSError, ValueError) as exc:
        parser.error(f"Check Git 2.28+ and temporary folder access. {exc}")


if __name__ == "__main__":
    main()
