# Follow one file through Git staging

[Table of contents](../../CONTENTS.md) · [Command dictionary](../../docs/command-dictionary.md)

Use Git installed locally and an editor such as VS Code. Run the five steps in order in a new disposable folder outside any existing repository. The commands work in Git Bash, PowerShell, and ordinary macOS/Linux terminals. Create and edit the text file using your editor.

This lab uses fictional connection states. No game, GitHub account, network access, paid service, or remote repository is required. You can later use the same workflow to record an observation from a [visual learning resource](../../docs/visual-learning-resources.md).

| Step | Last commit | Staging area | Working file |
| --- | --- | --- | --- |
| After 1 | Connected | Connected | Connected |
| After 2 | Connected | Disconnected | Disconnected plus uncertainty |
| After 4 | Connected | Connected | Disconnected plus uncertainty |
| After 5 | Disconnected plus uncertainty | Same | Same |

The staging area is also called the index. The table is a prediction to compare with your own output, not a claim that you completed the exercise.

1. [Create the first snapshot](01-first-snapshot.md)
2. [See two versions of one file](02-two-versions.md)
3. [Decode the two status columns](03-read-short-status.md)
4. [Unstage without deleting the edits](04-unstage-without-loss.md)
5. [Commit the complete observation](05-complete-the-observation.md)

If your output differs, inspect the two diffs and the saved file before continuing. Do not use a destructive reset to match the table.

## Play the staging game

From the root of a downloaded copy of the guide, run `python scripts/staging_game.py --shuffle` with Python 3.11 or newer. The five cases run offline and leave your files alone. You can play before installing Git. Omit `--shuffle` to repeat the original order.

Each screen shows three complete versions of one tracked file. Compare the last commit with the staged copy first. Then compare the staged copy with the working file. Pick A for clean, B for unstaged only, C for staged only, or D for both. Press Q to end early. Each explanation shows the comparisons behind the two status columns.

For a paper version, consider a file whose last commit says Online. You stage Offline, then type Online again and save without staging. Is the file clean?

<details>
<summary>Check the two comparisons</summary>

**D. Both comparisons changed.** The staged copy differs from the commit. The working file differs from the staged copy. Git reports `MM` even though your editor shows the original text. A plain commit would record Offline. To keep Online in the next snapshot, review both diffs and stage the file again. If this was the only change, there will be nothing left to commit.

</details>

The game covers ordinary tracked files with one line of text. For untracked files or conflicts, use the [status table](03-read-short-status.md) and [merge lab](../../labs/09-merge-conflicts.md).

## Finish condition

Explain how the same file held staged and unstaged changes at once. Show which inspection revealed each change. Completing this lab adds no questions to the quiz or cards to existing Anki decks.
