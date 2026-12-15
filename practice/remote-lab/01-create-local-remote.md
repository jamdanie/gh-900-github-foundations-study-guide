# Create a remote on your own computer

[Lab menu and setup](README.md)

## Try it

Start in a new empty practice folder outside existing repositories. Use Git 2.28 or newer. Run:

```sh
git init --bare --initial-branch=main shared.git
git clone shared.git writer
cd writer
git branch --show-current
```

The empty-repository warning is expected. Check the branch name. If the empty clone started on another branch, run `git branch -m main` inside this new writer folder before committing. In your editor create `report.txt` containing `State: connected`. Save it, then run:

```sh
git add report.txt
git commit -m "Record initial state"
git push -u origin main
```

Use your own Git identity if Git requests configuration.

## Check the result

The shared.git folder holds a bare repository, without an ordinary checked-out working tree. Writer has the editable file. The push sends the first commit to shared.git, which is local, not GitHub.

Before moving on, explain the result in your own words. If it differs, check the current directory, saved file, and Git status.

References: [fetch](https://git-scm.com/docs/git-fetch), [push](https://git-scm.com/docs/git-push), [merge](https://git-scm.com/docs/git-merge). Reviewed November 29, 2026.
