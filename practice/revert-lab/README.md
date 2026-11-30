# Correct a committed mistake

[Table of contents](../../CONTENTS.md) · [Command dictionary](../../docs/command-dictionary.md)

Use a new disposable local repository, Git, and a text editor. Follow the six steps in order. No remote, paid game, or GitHub login is needed. These are fictional notes for practice, not the author's test results.

1. [Record a baseline](01-baseline.md)
2. [Commit an unsupported conclusion](02-introduce-error.md)
3. [Inspect before undoing](03-inspect-change.md)
4. [Reverse the change with a new commit](04-revert.md)
5. [Verify content and history separately](05-verify-history.md)
6. [Explain what a revert cannot prove](06-explain-limits.md)

| Point in the exercise | File content | Commit count |
| --- | --- | --- |
| Baseline | Limited observation | 1 |
| Mistake | Unsupported conclusion | 2 |
| Reversal | Limited observation | 3 |

The learning goal is to distinguish restored content from deleted history. For a [game or visual exercise](../../docs/visual-learning-resources.md), record only what you observed, and correct an overstatement when you find it. This lab demonstrates Git behavior; it does not independently verify the note's claims.

If staging is unclear, start with the [staging lab](../staging-lab/README.md). If a command fails, inspect status and the reported error before continuing. Do not run this sequence in a repository containing work you need to keep.
