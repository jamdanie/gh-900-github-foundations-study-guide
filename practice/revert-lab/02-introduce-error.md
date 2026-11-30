# Commit an unsupported conclusion

[Lab menu](README.md)

## Task

Replace the line in result.txt with:

```text
Conclusion: every configuration is reliable.
```

This is intentionally incorrect reasoning for the exercise. Save and run:

```sh
git add result.txt
git commit -m "Introduce an overbroad conclusion for practice"
git status --short
```

## Check your understanding

The working tree is clean, but the statement is unsupported. A clean Git status does not establish factual accuracy. Keep this as a local exercise.

Sources: [Git revert](https://git-scm.com/docs/git-revert) and [Git show](https://git-scm.com/docs/git-show). Reviewed November 30, 2026.
