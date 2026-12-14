# Decision round: Git and GitHub basics

[All decision rounds](README.md) · [Chapter](../../chapters/01-git-basics.md)

Choose an answer and explain why the other choices do not fit before opening the explanation. These are original practice questions, not recalled exam content.

## 1. You are offline and want to record an already staged change in your local repository. Which operation fits?

A. Create a local commit

B. Open a PR on GitHub

C. Push the branch to GitHub

D. Change the repository's Watch setting

<details>
<summary>Answer and explanations</summary>

Correct answer: **A**.

- A. A commit records the staged content in local history and does not require a remote connection.
- B. A PR is hosted collaboration and does not substitute for a local commit.
- C. Push communicates with a remote and is a separate publishing step.
- D. Watch manages notifications, not local history.

</details>

## 2. You want to inspect exactly what is selected for the next commit. Which command fits?

A. git remote -v

B. git diff --staged

C. git fetch origin

D. git branch

<details>
<summary>Answer and explanations</summary>

Correct answer: **B**.

- A. This displays remote addresses.
- B. This displays the staged changes relative to the current commit.
- C. This retrieves remote information rather than showing the staged selection.
- D. This lists local branches rather than the selected file content.

</details>

## Hands-on challenge

On your sandbox branch, stage one small edit and inspect the staged diff. Explain why reading status alone would not show every changed line.

## Change the requirement

### Which sentence will be saved?

A fictional editor shows two changes in the same file.

| Place | Text |
| --- | --- |
| Last commit | Rack A |
| Staged copy | Rack A and B |
| Current editor text, saved to disk | Rack A, B and C |

You run a plain `git commit -m "Update rack list"` without staging again. Predict the committed text and what remains to review.

<details>
<summary>Check your reasoning</summary>

The commit records **Rack A and B**. The line adding C remains as an unstaged edit. Compare `git show HEAD:report.txt` with `git diff -- report.txt` if you reproduce this using a tracked file named report.txt.

If the goal changes to include C, inspect the working edit, stage the file again and check `git diff --staged` before committing. Saving the editor buffer alone leaves the staged copy unchanged.

</details>

[Try the related exercise or reference](../staging-lab/README.md) · [Record the distinction](../review-log.md)

Reading and sources: [related guide](../../docs/command-dictionary.md) and its linked official documentation. These rounds supplement the main quiz; two questions cannot establish mastery of a domain.
