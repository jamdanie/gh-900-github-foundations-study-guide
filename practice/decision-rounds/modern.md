# Decision round: Modern development

[All decision rounds](README.md) · [Chapter](../../chapters/04-modern-development.md)

Choose an answer and explain why the other choices do not fit before opening the explanation. These are original practice questions, not recalled exam content.

## 1. A developer needs a browser-based environment that can execute project tools. Which choice fits better than github.dev alone?

A. A repository star

B. A Codespace

C. A Markdown heading

D. A milestone

<details>
<summary>Answer and explanations</summary>

Correct answer: **B**.

- A. A star saves or signals interest in a repository.
- B. Codespaces provides hosted compute for development; github.dev alone is a browser editor.
- C. Formatting a document does not supply an execution environment.
- D. A milestone groups work rather than running it.

</details>

## 2. A workflow step uses run: to execute a Python command. What should you inspect to know whether that execution succeeded?

A. The AI message that suggested it

B. The repository's star count

C. The step result and output for the relevant run

D. Only the workflow's name

<details>
<summary>Answer and explanations</summary>

Correct answer: **C**.

- A. A suggestion is not an execution record.
- B. Stars do not report command results.
- C. The relevant step output and result provide evidence about that execution.
- D. A name describes the workflow but does not show what happened.

</details>

## Hands-on challenge

Open a real run and identify its commit, job, and step result. State which part is observed evidence and which part still needs a human to review.

## Change the requirement

### Find the first useful failure

A fictional run shows these results.

| Step | Outcome |
| --- | --- |
| Check out files | Passed |
| Run tests | Failed because expected Done differed from actual Todo |
| Check links | Skipped |

A teammate recommends rewriting all the links. What would you inspect first? What can you conclude about the links?

<details>
<summary>Check your reasoning</summary>

Open the **failed assertion** and compare the expected behavior with the function that maps the state. A skipped link check has no verdict. After resolving the mismatch, run the tests and link check separately so each produces evidence.

If the tests instead passed and the link step named a missing target, inspect the referring file, its relative path and capitalization. The first failing step changes the investigation.

</details>

[Try the related exercise or reference](../../labs/02-environments-and-actions.md) · [Record the distinction](../review-log.md)

Reading and sources: [related guide](../../docs/actions-in-plain-language.md) and its linked official documentation. These rounds supplement the main quiz; two questions cannot establish mastery of a domain.
