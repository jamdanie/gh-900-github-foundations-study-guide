# Find the matching rule

[Lab directory](README.md)

Keywords: tracked, untracked, ignored, index, history.

## Try it

Run:

```sh
git check-ignore -v extra.log
git ls-files -- session.log
```

Read the rule's source file, line number, pattern, and matching path.

## Check the result

The verbose check identifies the *.log pattern. The file listing confirms session.log is tracked. These commands answer different questions: what rule matches, and what is in the index.

Sources: [ignore rules](https://git-scm.com/docs/gitignore), [diagnosing rules](https://git-scm.com/docs/git-check-ignore), [removing index entries](https://git-scm.com/docs/git-rm). Reviewed December 3, 2026.
