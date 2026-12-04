# Explain a tracked log

[Checkpoint directory](README.md)

## Answer before looking

You added *.log to .gitignore, but an already committed log remains tracked. What explains that result?

<details>
<summary>Answer and reason</summary>

Ignore patterns do not stop tracking an existing file.

The pattern helps exclude untracked files. A tracked file needs a separate decision about removing its index entry.

</details>

## Change the question

Would this remove the old log from history? No. Earlier commits still contain it.

## Demonstrate it

Use the [matching practice set](../ignore-lab/README.md), then explain the result without reading its answer. For game-related scenarios, supplied data is fictional; do not describe it as your own test.

Source: [official documentation](https://git-scm.com/docs/gitignore), reviewed December 4, 2026.
