# Chapter 1: Git and GitHub basics

[Table of contents](../CONTENTS.md) · [Next chapter](02-repositories.md)

[Rack 7](README.md) · Fictional case 1 of 7

## Which version did you commit?

In a fictional data-center game, the screen says **Rack 7**. The team guide says **Rack 1**. You fix the number in `guide.md`, run `git add guide.md`, then add a sentence about a blinking light and save again.

You want to share just the number correction. If you run a plain `git commit` now, will the sentence go with it? How could you check first?

<details>
<summary>Check your reasoning</summary>

Only the number correction goes in. Git took a copy of the file when you staged it. Saving another edit left a newer version in your working folder.

Run `git diff --staged -- guide.md` to see the number change and `git diff -- guide.md` to see the sentence waiting outside the commit. After committing, the sentence should still show up in the second comparison.

</details>

<details>
<summary>You stage the file a second time. Which edits will go into the commit?</summary>

Run `git add guide.md` again before committing. Now both edits are staged. To select just one, unstage with `git restore --staged -- guide.md` in this existing repository, then use `git add -p guide.md` to pick separate chunks. If the edits appear together, split the chunk if Git offers that option or edit a saved copy and stage only the correction.

</details>

## Key terms

| Term | Meaning |
| --- | --- |
| Repository | Project files and their Git history. |
| Commit | A recorded snapshot in Git history. |
| Branch | A line of development within a repository. |
| Staging area | Content selected for the next commit. |

## Worked example

**“I saved it. Why do you still see the old line?”**

You're on a call. You can see your corrected sentence in the editor. Your partner refreshes GitHub twice. Same typo.

You run `git status -sb` and see this in a practice repository.

```text
## fix-intro...origin/fix-intro [ahead 1]
 M notes.md
```

Would you push now? Decide what you know about that one commit first.

<details>
<summary>Find the sentence</summary>

The branch is one commit ahead of your local record of the remote branch. The space before `M` means there’s also an unstaged edit. Either one could contain the correction.

1. Run `git diff -- notes.md`. If the corrected sentence appears as a new line here, pushing alone will leave that edit on your computer.
2. Check `git show HEAD -- notes.md` to see what the latest commit changed in that file.
3. If the fix is still unstaged, stage the intended edit, check `git diff --staged`, then commit. Review all outgoing commits before pushing your own branch.

</details>

## Where people get confused

Your partner may be reading `main`. Even after a successful push to `fix-intro`, they need to select that branch to see the change. If you committed in GitHub’s web editor, start by checking which branch received the commit.

## Read and try

- [Beginner route](../docs/beginner-start-here.md)
- [Command order and file state](../docs/git-step-by-step.md)
- [Command dictionary](../docs/command-dictionary.md)
- [Git in your editor](../labs/01-git-and-editors.md)
- [Markdown practice](../labs/07-markdown-and-triage.md)

## Visual branch practice

[Play the staging game](../practice/staging-lab/README.md#play-the-staging-game) to predict which version goes into each commit.

Use [Learn Git Branching or Oh My Git!](../docs/visual-learning-resources.md) with [lab 11](../labs/11-visual-git-challenge.md). Predict the change before clicking or typing. Then use [lab 12](../labs/12-read-a-local-history.md) to compare a real local history with the [branch diagram](../docs/visual-git-and-github.md). Explain which actions created history and which changed your current position.

## Practice and review

Quiz questions · [GHF-001](../practice/questions.md#ghf-001--basics) · [GHF-002](../practice/questions.md#ghf-002--basics) · [GHF-003](../practice/questions.md#ghf-003--basics) · [GHF-022](../practice/questions.md#ghf-022--basics) · [GHF-023](../practice/questions.md#ghf-023--basics)

[Try it · Local copies](../practice/remote-lab/README.md) · [Anki import](../practice/README.md#anki-import) · Main deck tag `gh900::basics`

After a push, which copy still needs to fetch?

Explain why a new local commit may not appear on GitHub. Then describe how you would check the branch and remote before trying another command.

Run five questions from the guide’s top folder with `python scripts/quiz.py --domain basics`. Save a missed idea in your [review log](../practice/review-log.md).

## Test the decision in a new situation

[Try two more scenarios](../practice/decision-rounds/basics.md) · [Review the answers in Anki](../practice/decision-rounds/README.md)

[Table of contents](../CONTENTS.md) · [Next chapter](02-repositories.md)
