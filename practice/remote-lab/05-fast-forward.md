# Apply the inspected change

[Lab menu and setup](README.md)

## Try it

Stay in reader. Confirm there are no local edits, then integrate:

```sh
git status --short
git merge --ff-only origin/main
git status --short
```

Open report.txt and compare the state with writer's file.

## Check the result

The fast-forward advances reader's branch to the incoming commit. The file now says disconnected. If you made extra commits or edits, stop and inspect instead of forcing the result. No merge commit is needed in the supplied sequence.

Before moving on, explain the result in your own words. If it differs, check the current directory, saved file, and Git status.

References: [fetch](https://git-scm.com/docs/git-fetch), [push](https://git-scm.com/docs/git-push), [merge](https://git-scm.com/docs/git-merge). Reviewed November 29, 2026.
