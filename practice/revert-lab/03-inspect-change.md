# Inspect before undoing

[Lab menu](README.md)

## Task

Run:

```sh
git log --oneline -2
git show HEAD -- result.txt
```

Read the removed and added lines. Explain what the latest commit changed and why that change should be reversed. Do not make another commit before step 4.

## Check your understanding

HEAD identifies the current commit. In this sequence it is the intentionally incorrect change. Inspecting the patch avoids assuming that the latest commit always contains the change you meant to undo.

Sources: [Git revert](https://git-scm.com/docs/git-revert) and [Git show](https://git-scm.com/docs/git-show). Reviewed November 30, 2026.
