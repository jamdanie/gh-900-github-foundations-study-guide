# See what the default stash leaves behind

[Lab menu](README.md)

## Try it

Run:

```sh
git stash push -m "Pause tracked observation"
git status --short
git stash list
```

Open notes.txt and check whether sketch.txt still exists.

## Expected result

The tracked edit is stored in a stash; notes.txt returns to its committed text. The untracked sketch remains. Do not assume a stash automatically includes every file.

Explain what is in the working folder and what is saved before moving on. Source: [Git stash documentation](https://git-scm.com/docs/git-stash), reviewed December 1, 2026.
