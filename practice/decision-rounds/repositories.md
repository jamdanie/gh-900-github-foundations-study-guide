# Decision round: Working with repositories

[All decision rounds](README.md) · [Chapter](../../chapters/02-repositories.md)

Choose an answer and explain why the other choices do not fit before opening the explanation. These are original practice questions, not recalled exam content.

## 1. A repository identifies owners for documentation paths, but their approval is not required to merge. What is missing from that description?

A. A larger README

B. A rule requiring the relevant review

C. A second fork

D. More stars

<details>
<summary>Answer and explanations</summary>

Correct answer: **B**.

- A. README length does not enforce a merge condition.
- B. Ownership identification and enforcing approval are different; inspect the applicable review rule.
- C. Creating a fork does not enforce a review in the source repository.
- D. Stars do not enforce access or merge rules.

</details>

## 2. A new contributor wants to learn the project's preferred process for proposing a correction. Which file is the best starting point?

A. CONTRIBUTING

B. LICENSE

C. The largest source file

D. A random workflow log

<details>
<summary>Answer and explanations</summary>

Correct answer: **A**.

- A. Contribution guidance explains how the project expects proposed changes.
- B. A license describes reuse terms, not necessarily the contribution process.
- C. File size does not identify contribution instructions.
- D. A log reports an execution result, not the general contribution process.

</details>

## Hands-on challenge

Find the contribution instructions in a repository you use. Record one requested check before proposing an edit. If the file is absent, say so instead of inventing guidance.

## Change the requirement

### Which file answers the contributor?

A reader can install your project but has three unanswered questions. Where should each answer live?

1. Which checks should I run before proposing a change?
2. Who reviews edits under the documentation directory?
3. How should I report a suspected security problem privately?

Choose from README, CONTRIBUTING, CODEOWNERS, and SECURITY. Explain what you would do if one is missing.

<details>
<summary>Check your reasoning</summary>

Start with **CONTRIBUTING** for checks, **CODEOWNERS** for ownership patterns and **SECURITY** for reporting guidance. A README can point readers to all three. Check whether the owner pattern actually matches the path. Required approval also depends on repository rules.

If a security policy is missing, look for the project’s official reporting channel before sharing sensitive details. If the new question is simply how to install the tool, start with the README.

</details>

[Try the related exercise or reference](../../docs/foundations-reference.md#files-and-publishing) · [Record the distinction](../review-log.md)

Reading and sources: [related guide](../../docs/foundations-reference.md) and its linked official documentation. These rounds supplement the main quiz; two questions cannot establish mastery of a domain.
