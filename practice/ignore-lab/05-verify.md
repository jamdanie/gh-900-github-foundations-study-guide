# Record and inspect the result

[Lab directory](README.md)

Keywords: tracked, untracked, ignored, index, history.

## Try it

Run:

```sh
git commit -m "Ignore local logs and stop tracking sample log"
git status --short --ignored
git ls-files -- session.log
git show HEAD~1:session.log
```

## Check the result

Both logs are ignored, and the tracked-file listing is empty for session.log. The historical file is still readable from the previous commit. Ignore rules and untracking do not erase history.

Sources: [ignore rules](https://git-scm.com/docs/gitignore), [diagnosing rules](https://git-scm.com/docs/git-check-ignore), [removing index entries](https://git-scm.com/docs/git-rm). Reviewed December 3, 2026.
