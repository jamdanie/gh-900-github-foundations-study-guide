# Explain what a revert cannot prove

[Lab menu](README.md)

## Task

Answer these original practice questions:

1. Did reverting delete the incorrect statement from all historical versions?
2. Does the restored wording prove the fictional test really ran?
3. If the file had contained a leaked credential, would reverting remove the exposure?

<details>
<summary>Answers</summary>

1. No. The earlier commit is still present.
2. No. Git records text, not independent proof of the event.
3. No. Revert does not erase the prior version. Follow the repository's security reporting process for an actual exposure; do not practice with real secrets.

</details>

## Check your understanding

Use this workflow to correct a mistaken game-observation note while keeping an understandable record. A revert can conflict in other histories; stop and inspect rather than assuming this simple result applies everywhere.

Sources: [Git revert](https://git-scm.com/docs/git-revert) and [Git show](https://git-scm.com/docs/git-show). Reviewed November 30, 2026.
