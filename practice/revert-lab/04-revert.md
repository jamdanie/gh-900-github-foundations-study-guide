# Reverse the change with a new commit

[Lab menu](README.md)

## Task

Confirm `git status --short` is empty, then run:

```sh
git revert --no-edit HEAD
git log --oneline -3
```

Open result.txt. This exercise targets an ordinary single-parent commit, not a merge.

## Check your understanding

The file returns to the limited observation, and history now contains a third commit. The incorrect commit remains in history. The --no-edit option accepts the generated commit message; it does not skip applying the reversal.

Sources: [Git revert](https://git-scm.com/docs/git-revert) and [Git show](https://git-scm.com/docs/git-show). Reviewed November 30, 2026.
