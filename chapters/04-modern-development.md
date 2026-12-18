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

**Your AI assistant suggests `python scripts/quiz.py --retry`. How do you check the flag?**

Open a terminal at the root of this guide. Try these commands with Python 3.11 or newer. On Windows you can use `py`, and on macOS or Linux you may need `python3`.

```sh
python scripts/quiz.py --help
python scripts/quiz.py --ids GHF-001 --retry-missed
```

Give a wrong answer on purpose. What happens to your first score if you get the retry right?

<details>
<summary>Check the flag and the score</summary>

The documented option is `--retry-missed`. Use the full spelling so your instructions stay clear even if a shorter prefix happens to work. You should see 0/1 for the first attempt and 1/1 for a correct retry. Run it again and answer correctly the first time. There’s nothing to retry.

</details>

## Where people get confused

You can fix the instructions in the browser editor. To see the scores, run Python locally or in a configured Codespace. If a teammate says Actions already tested this, open the job log and look for the retry test. Even a job linked to a deployment environment might only write a summary. Read the steps to see what ran.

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
