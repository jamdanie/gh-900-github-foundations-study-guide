# Decision round: Project management

[All decision rounds](README.md) · [Chapter](../../chapters/05-project-management.md)

Choose an answer and explain why the other choices do not fit before opening the explanation. These are original practice questions, not recalled exam content.

## 1. A Project should group tasks into repeating two-week study periods. Which field fits that requirement?

A. Iteration

B. Repository visibility

C. Default branch

D. Release asset

<details>
<summary>Answer and explanations</summary>

Correct answer: **A**.

- A. Iterations associate work with repeating time blocks.
- B. Visibility controls the audience, not scheduling periods.
- C. A default branch is a repository setting, not a planning field.
- D. An asset belongs to a release rather than a recurring schedule.

</details>

## 2. The same Project items should be inspected by status and by planned timing. What is the appropriate approach?

A. Create duplicate issues for each layout

B. Use suitable board and roadmap views

C. Close all issues before changing the layout

D. Change each issue into a repository

<details>
<summary>Answer and explanations</summary>

Correct answer: **B**.

- A. Duplicating tasks makes multiple records for the same work unnecessarily.
- B. Views can display the same underlying items for different planning questions.
- C. Closing work is not a prerequisite for choosing a planning layout.
- D. An issue and a repository are different kinds of objects.

</details>

## Hands-on challenge

Use a sandbox Project to compare two views of the same items. Explain which fields each view uses, and verify that the items were not duplicated.

## Change the requirement

### Why does an empty board still have work?

Use the four-row mission table. The view selects design items in Todo. A teammate sees no cards and concludes that the design task was deleted. Which single change to the view would locate it without editing any task?

Then predict the result if the banner moves from Done to Todo while the original filter remains active.

<details>
<summary>Check your reasoning</summary>

Remove the **Status condition** and keep the design label. Add banner should appear with its original Done status. The earlier combination required both fields to match.

If the banner moves to Todo, it matches both original conditions and appears in the original view. Clearing a filter changes what you see. Moving a card changes the underlying item. You can practice the empty view in the offline game.

</details>

[Try the related exercise or reference](../github-missions/03-read-a-filtered-board.md#play-offline) · [Record the distinction](../review-log.md)

Reading and sources: [related guide](../../docs/common-decisions.md) and its linked official documentation. These rounds supplement the main quiz; two questions cannot establish mastery of a domain.
