# Decision round: Collaboration

[All decision rounds](README.md) · [Chapter](../../chapters/03-collaboration.md)

Choose an answer and explain why the other choices do not fit before opening the explanation. These are original practice questions, not recalled exam content.

## 1. You want notifications for one issue conversation without watching all repository activity. What best fits?

A. Subscribe to that issue

B. Create a release

C. Rename the default branch

D. Clone the repository again

<details>
<summary>Answer and explanations</summary>

Correct answer: **A**.

- A. A thread subscription targets that conversation.
- B. A release packages a version; it does not subscribe you to this issue.
- C. Renaming a branch does not select conversation notifications.
- D. Another clone does not configure GitHub thread notifications.

</details>

## 2. In GitHub issue and PR search, you want open PRs that request your review. Which query fits?

A. is:issue is:open assignee:@me

B. is:pr is:merged

C. is:pr is:open review-requested:@me

D. is:issue label:documentation

<details>
<summary>Answer and explanations</summary>

Correct answer: **C**.

- A. This searches assigned open issues, not requested PR reviews.
- B. This searches merged PRs instead of pending reviews.
- C. This selects open PRs requesting your review.
- D. This selects labeled issues and does not express the review request.

</details>

## Hands-on challenge

Inspect one thread's subscription control, then search your own repository for assigned open issues. Explain why notification subscription and task assignment are different.

## Change the requirement

### The wrong branch received the fix

The default branch is main. A pull request includes `Closes #12` and merges into a separate preview branch. The author says the task is finished because the pull request shows Merged.

What should you inspect before reporting the issue closed? How would your answer change if the pull request had targeted main?

<details>
<summary>Check your reasoning</summary>

Inspect the **base branch** and open issue 12 to read its actual state. The closing keyword does not take effect on a pull request targeting a non-default branch. The preview merge only establishes that preview received the change.

For a qualifying merge into main, the closing keyword can close the referenced issue. Confirm the number, issue state and resulting file on main. A bare reference such as “See #12” gives readers context without requesting automatic closure.

</details>

[Try the related exercise or reference](../../docs/foundations-reference.md#repositories-and-collaboration) · [Record the distinction](../review-log.md)

Reading and sources: [related guide](../../docs/common-decisions.md) and its linked official documentation. These rounds supplement the main quiz; two questions cannot establish mastery of a domain.
