# Chapter 1: Git and GitHub basics

[Play the five-case staging game](../practice/staging-lab/README.md#play-the-staging-game) to predict what Git will report after you save, stage, and edit the same file again.

[Table of contents](../CONTENTS.md) · [Next chapter](02-repositories.md)

Git records file versions. GitHub hosts repositories and provides collaboration tools. Begin by explaining where a change exists: in your working files, in the staging area, in a local commit, or on GitHub.

Keywords to recognize: commit, branch, index, staging, push, fetch.

Learning goal: Explain where changes are saved.

[Chapter directory](README.md) · [Choose a learning path](../docs/learning-paths.md)

## Key terms

| Term | Meaning |
| --- | --- |
| Repository | Project files and their Git history. |
| Commit | A recorded snapshot in Git history. |
| Branch | A line of development within a repository. |
| Staging area | Content selected for the next commit. |

## Worked example

You correct a sentence in a local note and save it. The file changed, but no commit exists yet. Stage the note, inspect the staged diff, and commit. That commit is still local until you push. If you instead edit and commit through GitHub's website, the commit is already hosted there.

## Where people get confused

Saving and committing both preserve something, but they preserve different things. A saved working file is not automatically a historical checkpoint. A commit also does not automatically publish local work.

## Read and try

- [Beginner route](../docs/beginner-start-here.md)
- [Command order and file state](../docs/git-step-by-step.md)
- [Command dictionary](../docs/command-dictionary.md)
- [Git in your editor](../labs/01-git-and-editors.md)
- [Markdown practice](../labs/07-markdown-and-triage.md)

The linked guides include product documentation and sources. Use the [official topic outline](../docs/exam-outline.md) for scope; this chapter is a reading route, not a complete replacement for the official objectives.

## Visual branch practice

Use [Learn Git Branching or Oh My Git!](../docs/visual-learning-resources.md) with [lab 11](../labs/11-visual-git-challenge.md). Predict the change before clicking or typing. Then use [lab 12](../labs/12-read-a-local-history.md) to compare a real local history with the [branch diagram](../docs/visual-git-and-github.md). Explain which actions created history and which changed your current position.

## Practice and review

Browser questions in round order — [GHF-001](../practice/questions.md#ghf-001--basics) · [GHF-002](../practice/questions.md#ghf-002--basics) · [GHF-003](../practice/questions.md#ghf-003--basics) · [GHF-022](../practice/questions.md#ghf-022--basics) · [GHF-023](../practice/questions.md#ghf-023--basics)

[Try it — Local copies](../practice/remote-lab/README.md) · [Anki import](../practice/README.md#anki-import) · Main deck tag `gh900::basics`

After a push, which copy still needs to fetch?

Explain why a new local commit may not appear on GitHub. Then describe how you would check the branch and remote before trying another command.

From the repository root, use `python scripts/quiz.py --domain basics` for the existing five-question domain sample. The sample is not a readiness prediction. Record what you could explain and what still needs practice in the [review log](../practice/review-log.md).


## Test the decision in a new situation

Open the [git and github basics decision round](../practice/decision-rounds/basics.md) for two original questions and a hands-on challenge. Explain why each alternative does not fit, then change one requirement to make a different choice appropriate. The [companion Anki deck](../practice/decision-rounds/README.md) includes these questions with explanations for every option.

[Table of contents](../CONTENTS.md) · [Next chapter](02-repositories.md)
