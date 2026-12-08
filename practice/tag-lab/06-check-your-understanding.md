# 6. Check your understanding

[Lab directory](README.md) · [Main contents](../../CONTENTS.md)

Keywords: recall, version, branch, evidence.

Answer before reading the explanations.

1. Your teammate asks for the original one-sentence report. Which command prints it without changing your working file?
2. You made the second commit on main. Why does the tag still show the first report?
3. A release uses `study-v1`. Does it include the throughput clarification?
4. Does a clean working tree prove the report's claim is accurate?
5. Did creating the local tag publish a GitHub release?

## Worked answers

1. `git show study-v1:report.txt`. It selects the file stored at the tagged version.
2. Committing advanced main. It did not move the existing tag.
3. No. The clarification was added in the next commit.
4. No. Clean means there are no pending changes reported by Git; checking the claim requires evidence about the content.
5. No. The tag remains local, and a GitHub release is a separate publishing action.

## Apply it to visual learning

Use the [free tools and optional games](../../docs/visual-learning-resources.md) or the [fictional simulation case](../simulation-case-study.md). Save a short observation, commit it, and tag that checkpoint. Add a clearly labeled explanation of what the observation cannot establish, then compare the versions. Use your own actual observations if you run a game; do not copy the fictional claim as a real result.

You finish when you can explain which version a reader receives and show the relevant file content. Record that result in the [review log](../review-log.md).

[Previous step](05-explain-the-change.md) · [Return to lab directory](README.md)
