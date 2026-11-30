# Verify content and history separately

[Lab menu](README.md)

## Task

Run:

```sh
git diff HEAD~2 HEAD -- result.txt
git show HEAD -- result.txt
git status --short
```

Predict which output is empty before running each command.

## Check your understanding

The first comparison is empty because the current file matches the baseline. The second shows the reversal patch. Status is empty if no extra edits exist. Matching content does not mean the two commits have the same identity or history.

Sources: [Git revert](https://git-scm.com/docs/git-revert) and [Git show](https://git-scm.com/docs/git-show). Reviewed November 30, 2026.
