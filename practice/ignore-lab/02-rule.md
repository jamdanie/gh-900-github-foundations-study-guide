# Add an ignore pattern

[Lab directory](README.md)

Keywords: tracked, untracked, ignored, index, history.

## Try it

Create a file named exactly `.gitignore` containing:

```text
*.log
```

Create extra.log with harmless text. Run:

```sh
git status --short --ignored
```

## Check the result

The new log should appear with !!, meaning ignored. The already tracked session.log remains tracked. An ignore rule is not a command to delete previously committed files.

Sources: [ignore rules](https://git-scm.com/docs/gitignore), [diagnosing rules](https://git-scm.com/docs/git-check-ignore), [removing index entries](https://git-scm.com/docs/git-rm). Reviewed December 3, 2026.
