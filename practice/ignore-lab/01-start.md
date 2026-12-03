# Create harmless practice files

[Lab directory](README.md)

Keywords: tracked, untracked, ignored, index, history.

## Try it

In a new empty folder outside other repositories, run `git init`. In your editor create report.md containing `# Simulated observation` and session.log containing `Demo log only`. Save both, then run:

```sh
git add report.md session.log
git commit -m "Record initial practice files"
```

Use your own author identity if Git requests it.

## Check the result

Both files are tracked. The log is deliberately committed so you can see why a later ignore rule does not stop tracking it.

Sources: [ignore rules](https://git-scm.com/docs/gitignore), [diagnosing rules](https://git-scm.com/docs/git-check-ignore), [removing index entries](https://git-scm.com/docs/git-rm). Reviewed December 3, 2026.
