# Keep the local log but stop tracking it

[Lab directory](README.md)

Keywords: tracked, untracked, ignored, index, history.

## Try it

Run:

```sh
git rm --cached session.log
git add .gitignore
git diff --staged
```

Open session.log in your editor before committing.

## Check the result

The log still exists locally. Its deletion from the tracked snapshot is staged, along with the new ignore file. The --cached option matters: this exercise removes the index entry, not the working file.

Sources: [ignore rules](https://git-scm.com/docs/gitignore), [diagnosing rules](https://git-scm.com/docs/git-check-ignore), [removing index entries](https://git-scm.com/docs/git-rm). Reviewed December 3, 2026.
