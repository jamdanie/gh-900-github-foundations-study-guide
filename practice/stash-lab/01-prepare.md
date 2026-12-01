# Prepare tracked and untracked notes

[Lab menu](README.md)

## Try it

In a new empty folder outside other repositories, run `git init`. Create notes.txt in your editor containing `Observation: not started`, save it, then run:

```sh
git add notes.txt
git commit -m "Start practice notes"
```

Configure your own Git identity if requested. Now change notes.txt to `Observation: connection changed` and create sketch.txt containing `Diagram draft`. Save both without staging.

## Expected result

Status should show an edited tracked file and an untracked file. These are fictional game notes, not actual observations.

Explain what is in the working folder and what is saved before moving on. Source: [Git stash documentation](https://git-scm.com/docs/git-stash), reviewed December 1, 2026.
