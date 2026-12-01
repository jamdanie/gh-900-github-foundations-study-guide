# Recover and record the complete note

[Lab menu](README.md)

## Try it

Run:

```sh
git stash apply
git status --short
```

Inspect both recovered files before continuing:

```sh
git add notes.txt sketch.txt
git diff --staged
git commit -m "Record observation and diagram draft"
git stash list
```

## Expected result

Both files are recorded in the branch commit after your review. The two stash entries still exist; this lab deliberately leaves them available. Do not apply the older stash again just because it remains listed.

Explain what is in the working folder and what is saved before moving on. Source: [Git stash documentation](https://git-scm.com/docs/git-stash), reviewed December 1, 2026.
