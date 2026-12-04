# Select the comparison

[Checkpoint directory](README.md)

## Answer before looking

You staged a note, then edited it again. Which comparison shows what is currently selected for the next commit?

<details>
<summary>Answer and reason</summary>

git diff --staged

It compares the index with the last commit. Plain git diff shows changes between the working file and index.

</details>

## Change the question

What changes if you want only the edits made after staging? Use plain git diff.

## Demonstrate it

Use the [matching practice set](../staging-lab/README.md), then explain the result without reading its answer. For game-related scenarios, supplied data is fictional; do not describe it as your own test.

Source: [official documentation](https://git-scm.com/docs/git-diff), reviewed December 4, 2026.
