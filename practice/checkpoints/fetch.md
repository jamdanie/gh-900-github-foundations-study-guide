# Inspect incoming work

[Checkpoint directory](README.md)

## Answer before looking

Another working copy pushed a new commit. You want to download its history before deciding whether to integrate it. What action fits?

<details>
<summary>Answer and reason</summary>

git fetch origin

Fetch updates the remote-tracking information for the configured remote. It does not itself merge the incoming branch into your checked-out branch.

</details>

## Change the question

Why might the working file still show the old text? Integration has not happened yet.

## Demonstrate it

Use the [matching practice set](../remote-lab/README.md), then explain the result without reading its answer. For game-related scenarios, supplied data is fictional; do not describe it as your own test.

Source: [official documentation](https://git-scm.com/docs/git-fetch), reviewed December 4, 2026.
