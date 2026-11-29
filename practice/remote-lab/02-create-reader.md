# Create a second working copy

[Lab menu and setup](README.md)

## Try it

From writer, run:

```sh
cd ..
git clone shared.git reader
cd reader
git log --oneline -1
git remote -v
```

Open reader/report.txt in your editor. Then return to writer:

```sh
cd ../writer
```

## Check the result

Reader starts with the connected state and the initial commit. Both working copies point to the same local shared repository. They remain separate directories with separate working files.

Before moving on, explain the result in your own words. If it differs, check the current directory, saved file, and Git status.

References: [fetch](https://git-scm.com/docs/git-fetch), [push](https://git-scm.com/docs/git-push), [merge](https://git-scm.com/docs/git-merge). Reviewed November 29, 2026.
