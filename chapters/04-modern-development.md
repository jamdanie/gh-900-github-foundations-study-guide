# Chapter 4: Automation, editors, and AI

[Table of contents](../CONTENTS.md) · [Previous chapter](03-collaboration.md) · [Next chapter](05-project-management.md)

[Rack 7](README.md) · Fictional case 4 of 7

## What did the green check prove?

An AI assistant says the fictional Rack 7 guide is ready. The latest Actions run shows two successful steps.

- Checkout the repository.
- Check that each Markdown link points to an existing file.

Would the same run pass if the guide still said Rack 1? What evidence would settle the question?

<details>
<summary>Check your reasoning</summary>

Yes, if the links still work. The runner checked the file paths. The number is ordinary text. Open the file at the commit the run tested and compare the instruction with the label on the map.

Try asking the assistant, “What claim does this check leave untested? Give me one edit that would slip through.” Compare its answer with the actual workflow steps.

</details>

<details>
<summary>The workflow checks a list of labels too. What could still be wrong?</summary>

A new step compares the guide with a saved list of rack labels. A pass now supports agreement with that list. If the game changed yesterday, check when the list was last updated. Two outdated files can agree.

</details>

## Key terms

| Term | Meaning |
| --- | --- |
| Workflow | A configured automated process. |
| Job | A group of workflow steps executed on a runner. |
| Runner | The machine executing a job. |
| Dev container | Configuration for a container-based development environment. |

## Worked example

You want to correct a typo and then run the project tests. A browser edit may handle the typo, but running tests requires an execution environment such as your local setup or a Codespace. An AI suggestion can explain a command; the output of an actual run is the evidence that the command executed.

## Where people get confused

A slash command in chat is not a Git command in a terminal. Available AI commands depend on the client. A named deployment environment also does not mean an application was deployed: read the workflow steps and results.

## Read and try

- [Read an Actions workflow](../docs/actions-in-plain-language.md)
- [Environments and automation lab](../labs/02-environments-and-actions.md)
- [Copilot prompts and commands](../docs/copilot-prompts.md)
- [Editors, Codespaces, and plans](../docs/foundations-reference.md)

## Inspect a real run

Open a workflow run and locate its commit, job, and step output. Predict what the checkout step makes available before reading later logs. Use the [modern development mission](../practice/visual-missions.md) and record only results you observed. [GitHub's interactive courses](../docs/visual-learning-resources.md) provide another route into repository-based practice.

## Practice and review

Quiz questions · [GHF-010](../practice/questions.md#ghf-010--modern) · [GHF-011](../practice/questions.md#ghf-011--modern) · [GHF-012](../practice/questions.md#ghf-012--modern) · [GHF-028](../practice/questions.md#ghf-028--modern) · [GHF-029](../practice/questions.md#ghf-029--modern)

[Try it · Test evidence](../practice/hands-on-challenges/06-ai-teach-back.md) · [Anki import](../practice/README.md#anki-import) · Main deck tag `gh900::modern`

What would show that a suggested test actually ran?

Identify the event, job, runner, and steps in this repository's checks workflow. Explain which result would support saying the tests passed.

Run five questions from the guide’s top folder with `python scripts/quiz.py --domain modern`. Save a missed idea in your [review log](../practice/review-log.md).

## Test the decision in a new situation

[Try two more scenarios](../practice/decision-rounds/modern.md) · [Review the answers in Anki](../practice/decision-rounds/README.md)

[Table of contents](../CONTENTS.md) · [Previous chapter](03-collaboration.md) · [Next chapter](05-project-management.md)
