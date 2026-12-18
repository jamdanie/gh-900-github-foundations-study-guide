# Chapter 5: Projects and planning

[Table of contents](../CONTENTS.md) · [Previous chapter](04-modern-development.md) · [Next chapter](06-security-administration.md)

[Rack 7](README.md) · Fictional case 5 of 7

## Where did the card go?

The fictional team has three tasks. Your board shows only items assigned to you with status In progress.

- Correct Rack 7 label | you | In review
- Check map caption | you | In progress
- Verify warning | Lee | In progress

Which card is visible? How could you find the missing label correction without creating another issue?

<details>
<summary>Check your reasoning</summary>

Only Check map caption matches both conditions. Remove the status filter and keep the assignee filter. You should now see both your tasks. Lee’s task stays hidden.

Open the original issue to check whether it’s still open. A Project status and an issue’s open or closed state can change separately. Check the Project’s automation before assuming one changed the other.

</details>

<details>
<summary>The team wants to plan around Friday. Which view would you open?</summary>

The team needs to see whether the label correction will finish before Friday. Add or inspect the scheduled dates and use a roadmap. A board grouped by status alone can’t tell you when a task is due.

</details>

## Key terms

| Term | Meaning |
| --- | --- |
| Project | Organizes and tracks work items. |
| Board | A view that groups items into columns. |
| Milestone | Groups repository work toward a target. |
| Iteration | A field for repeating work periods. |

## Worked example

**It’s Thursday. You have time for one task before Friday’s study group.**

| Issue | Status | Target day | Waiting on |
| --- | --- | --- | --- |
| Check the answer key | In progress | Thursday | Nothing |
| Record a walkthrough | In progress | Friday | Corrected answer key |
| Fix the cover image | Todo | Thursday | Nothing |

The board shows two cards under In progress. Which one would you finish first? Which view makes your reasoning easiest to explain?

<details>
<summary>Make the call</summary>

Check the key. It’s due today and the recording depends on it. The cover is also due today, so tell the group it needs another volunteer or a new date.

A table puts the deadline and dependency side by side. A board helps you see work by status. For a roadmap, use real date fields for the schedule. You can keep all three views in one Project and edit the same items.

</details>

## Where people get confused

You move the answer key to Done. Is the issue closed? Open it and check. A workflow can connect those two changes. The board alone doesn’t tell you which workflows are enabled.

## Read and try

- [Project board lab](../labs/03-project-board.md)
- [Dates and timelines lab](../labs/08-timeline-and-file-maintenance.md)
- [Milestones, iterations, and searches](../docs/common-decisions.md)

## Use one dataset in two views

Add your chosen practice tasks to a sandbox Project. Display the same items as a board and a table, then explain which question each view answers more easily. Track the [hands-on missions](../practice/visual-missions.md) if you need task ideas. Inspect the linked issue state before assuming that moving its card closed it.

## Practice and review

Quiz questions · [GHF-013](../practice/questions.md#ghf-013--projects) · [GHF-014](../practice/questions.md#ghf-014--projects) · [GHF-015](../practice/questions.md#ghf-015--projects) · [GHF-030](../practice/questions.md#ghf-030--projects) · [GHF-031](../practice/questions.md#ghf-031--projects)

[Try it · Project views](../practice/github-missions/03-read-a-filtered-board.md) · [Anki import](../practice/README.md#anki-import) · Main deck tag `gh900::projects`

Which filter hides the item after its status changes?

Choose an iteration for recurring study periods and a date field for one planned finish date. Explain what information each stores and what a roadmap helps you see.

Run five questions from the guide’s top folder with `python scripts/quiz.py --domain projects`. Save a missed idea in your [review log](../practice/review-log.md).

## Test the decision in a new situation

[Try two more scenarios](../practice/decision-rounds/projects.md) · [Review the answers in Anki](../practice/decision-rounds/README.md)

[Table of contents](../CONTENTS.md) · [Previous chapter](04-modern-development.md) · [Next chapter](06-security-administration.md)
