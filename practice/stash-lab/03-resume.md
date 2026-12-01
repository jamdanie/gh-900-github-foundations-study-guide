# Apply the saved work and inspect it

[Lab menu](README.md)

## Try it

Run:

```sh
git stash apply
git diff -- notes.txt
git stash list
```

Read notes.txt and sketch.txt.

## Expected result

The observation edit returns. The stash remains listed after apply. This makes it possible to inspect the recovered work before choosing whether to remove the saved entry.

Explain what is in the working folder and what is saved before moving on. Source: [Git stash documentation](https://git-scm.com/docs/git-stash), reviewed December 1, 2026.
