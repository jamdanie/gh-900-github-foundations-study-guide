# Fetch without changing the working file

[Lab menu and setup](README.md)

## Try it

From reader, run:

```sh
git fetch origin
git log --oneline main..origin/main
git diff main origin/main -- report.txt
```

Inspect reader/report.txt again.

## Check the result

The fetched remote-tracking reference origin/main now identifies the newer commit. The log shows the incoming commit, and the diff shows its state change. Reader's current branch and working file have not yet advanced.

Before moving on, explain the result in your own words. If it differs, check the current directory, saved file, and Git status.

References: [fetch](https://git-scm.com/docs/git-fetch), [push](https://git-scm.com/docs/git-push), [merge](https://git-scm.com/docs/git-merge). Reviewed November 29, 2026.
