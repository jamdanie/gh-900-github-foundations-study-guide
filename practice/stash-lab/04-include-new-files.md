# Pause both files

[Lab menu](README.md)

## Try it

With both files restored, run:

```sh
git stash push -u -m "Pause observation and sketch"
git status --short
git stash list
```

Inspect the directory using your editor.

## Expected result

The -u option includes untracked files. The sketch is absent from the working directory, and notes.txt is back at its baseline. Two stash entries now exist: the newest contains both pieces of work. Ignored files are not covered by this demonstration.

Explain what is in the working folder and what is saved before moving on. Source: [Git stash documentation](https://git-scm.com/docs/git-stash), reviewed December 1, 2026.
