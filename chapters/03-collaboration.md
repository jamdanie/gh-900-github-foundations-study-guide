# Chapter 3: Collaboration and review

[Table of contents](../CONTENTS.md) · [Previous chapter](02-repositories.md) · [Next chapter](04-modern-development.md)

[Rack 7](README.md) · Fictional case 3 of 7

## Would you approve this one-line fix?

A teammate submits this change to the fictional game guide. Your issue asked for the label to match the map. All automated checks passed.

- Before: Select Rack 1 to see the warning.
- After: Select Rack 7 to clear the warning.

You’ve seen the warning appear when selecting Rack 7. What would you write in the pull request review?

<details>
<summary>Check your reasoning</summary>

“The rack number matches the map. When I select Rack 7, the warning appears. Could we keep ‘to see the warning’ and change just the number?”

The edit changed two things. A check for broken links could pass either sentence. In **Files changed**, compare the new wording with the issue. Ask the author to update the same branch, then read the latest diff and check its results.

</details>

<details>
<summary>Another player finds the button that clears the warning. Does it belong in this fix?</summary>

A second player confirms the warning clears only after pressing Acknowledge. Keep the label correction small. If the guide needs a separate dismissal step, describe the exact action and check it independently.

</details>

## Key terms

| Term | Meaning |
| --- | --- |
| Issue | Tracks a task, request, or problem. |
| Pull request | Proposes changes between branches for discussion and review. |
| Discussion | Supports questions and broader conversation. |
| Diff | Shows the changes being compared. |

## Worked example

**You asked for a clearer score. Did you get one?**

In a fictional quiz, you got four out of five right and answered the missed question correctly on a retry. The issue asks for both scores to be visible. A draft pull request changes the output.

```diff
- First round: 4/5
+ Final score: 5/5
```

Write one review comment that gives the author a way to test your suggestion.

<details>
<summary>Compare review comments</summary>

“Scoring is broken” leaves the author guessing. Try “I missed one question and got it right on retry. Now I see 5/5 and can’t tell how I did on the first attempt. Could we show First round 4/5 and Retry 1/1 on separate lines?”

The issue gives you the expected behavior. **Files changed** shows what the branch proposes. In **Checks**, look for a test that actually covers a missed answer followed by a successful retry.

</details>

## Where people get confused

A draft is open for feedback. The author still needs to mark it ready for review and meet the branch requirements before merging. If the author pushes a second fix, check which commit the test ran against before relying on the result.

## Read and try

- [Issues, PRs, Gists, Wikis, and Pages](../docs/foundations-reference.md)
- [Notifications and search](../docs/common-decisions.md)
- [Triage lab](../labs/07-markdown-and-triage.md)
- [PR review lab](../labs/10-review-a-pull-request.md)
- [Merge-conflict lab](../labs/09-merge-conflicts.md)

## Turn an observation into a PR

Use [lab 13](../labs/13-observation-to-pull-request.md) to turn a Git exercise or game observation into an issue and a reviewed note. Check the destination repository before opening the PR. The [review diagram](../docs/visual-git-and-github.md) helps separate correct content from satisfied merge requirements.

## Practice and review

Quiz questions · [GHF-007](../practice/questions.md#ghf-007--collaboration) · [GHF-008](../practice/questions.md#ghf-008--collaboration) · [GHF-009](../practice/questions.md#ghf-009--collaboration) · [GHF-026](../practice/questions.md#ghf-026--collaboration) · [GHF-027](../practice/questions.md#ghf-027--collaboration)

[Try it · Review feedback](../practice/visual-drills/04-match-review-feedback.md) · [Anki import](../practice/README.md#anki-import) · Main deck tag `gh900::collaboration`

Which line should change before the reviewer checks again?

Explain what you would do if a reviewer requested one more example in an open PR. Describe which branch you would edit and which check result you would inspect.

Run five questions from the guide’s top folder with `python scripts/quiz.py --domain collaboration`. Save a missed idea in your [review log](../practice/review-log.md).

## Follow-up: review a diagram and its claim

Complete [lab 14](../labs/14-explain-with-a-diagram.md), then try the [simulation case study](../practice/simulation-case-study.md). Review both the diagram's syntax and the meaning of its labels. A rendered picture can still communicate an unsupported conclusion. Compare your review with the [worked example](../practice/worked-simulation-review.md).

## Test the decision in a new situation

[Try two more scenarios](../practice/decision-rounds/collaboration.md) · [Review the answers in Anki](../practice/decision-rounds/README.md)

[Table of contents](../CONTENTS.md) · [Previous chapter](02-repositories.md) · [Next chapter](04-modern-development.md)
