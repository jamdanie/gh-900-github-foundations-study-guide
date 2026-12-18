# Chapter 2: Working with repositories

[Table of contents](../CONTENTS.md) · [Previous chapter](01-git-basics.md) · [Next chapter](03-collaboration.md)

[Rack 7](README.md) · Fictional case 2 of 7

## Where does the fix belong?

The fictional Rack 7 guide has two copies. The README calls `guide.md` the source. A banner on the polished web page says it’s rebuilt from that file every Friday. The project’s CONTRIBUTING file asks for a screenshot description with corrections.

Which copy should you edit, and what would you include so someone else can check your work?

<details>
<summary>Check your reasoning</summary>

Edit `guide.md`. A direct edit to the generated page could disappear on Friday. In the change description, tell the reviewer where to look in the game and what the screen shows. For example, “Open the map and select the blinking rack. Its label reads Rack 7. The guide currently says Rack 1.”

Read the contribution instructions even for a one-character fix. A maintainer can check that description without guessing which screen you saw.

</details>

<details>
<summary>The source is already correct. Where would you look next?</summary>

The source already says Rack 7. The website still says Rack 1. Compare the published version with the latest source and check the last build before opening a second correction. The old page could simply be waiting for Friday.

</details>

## Key terms

| Term | Meaning |
| --- | --- |
| README | Explains the project and how to use it. |
| CONTRIBUTING | Explains how to propose changes. |
| CODEOWNERS | Identifies owners for matching file paths. |
| SECURITY | Describes how to report security concerns. |

## Worked example

**A new reader gets stuck before the first exercise.**

The fictional README says to open `cards.csv`. The only deck in the folder is `cards.tsv`, and the import instructions say to choose a tab as the separator.

Do you rename the deck or edit the README? What would you check before committing?

<details>
<summary>Try the import first</summary>

Open the deck as plain text and check how its fields are separated. If the tab-separated file imports correctly and the other instructions already point to it, change the filename in the README. Renaming the deck could break those working instructions.

Read `CONTRIBUTING.md` for the project’s submission process. If `CODEOWNERS` covers the README, look there for the reviewer GitHub can request when the PR is ready.

</details>

## Where people get confused

A maintainer asks two different questions. “Who reviews this?” points you to CODEOWNERS. “Can we merge without their approval?” sends you to the rules on the target branch.

Taking the deck to another project? Check the license and any deck-specific terms first. Being able to download the file tells you nothing about permission to redistribute it.

## Read and try

- [Repository files and licensing](../docs/foundations-reference.md)
- [Fork versus template](../docs/common-decisions.md)
- [Insights and dependencies](../docs/insights-and-security-tools.md)
- [File maintenance lab](../labs/08-timeline-and-file-maintenance.md)

## Map the repository before editing

Draw a small file map of your own sandbox. Beside README, CONTRIBUTING, and SECURITY, write the question each file answers. If a file is absent, record that accurately instead of inventing its contents. Use the [repository mission](../practice/visual-missions.md) to check whether another reader could find the right instructions.

## Practice and review

Quiz questions · [GHF-004](../practice/questions.md#ghf-004--repositories) · [GHF-005](../practice/questions.md#ghf-005--repositories) · [GHF-006](../practice/questions.md#ghf-006--repositories) · [GHF-024](../practice/questions.md#ghf-024--repositories) · [GHF-025](../practice/questions.md#ghf-025--repositories)

[Try it · Starting files](../practice/github-missions/01-fork-or-template.md) · [Anki import](../practice/README.md#anki-import) · Main deck tag `gh900::repositories`

What changes if you plan to send your correction upstream?

Choose the file you would read before reporting a vulnerability. Explain why opening a public issue is not automatically the right first step.

Run five questions from the guide’s top folder with `python scripts/quiz.py --domain repositories`. Save a missed idea in your [review log](../practice/review-log.md).

## Follow-up: what should the reader receive?

Compare a current README with a tagged version and release notes using [tags and releases](../docs/tags-and-release-notes.md). Explain whether the reader needs instructions, a website, or a specific downloadable version. Use the [publishing comparison](../docs/choose-a-publishing-feature.md) to justify the choice. Release practice is supporting material, not an additional weighted exam domain.

## Test the decision in a new situation

[Try two more scenarios](../practice/decision-rounds/repositories.md) · [Review the answers in Anki](../practice/decision-rounds/README.md)

[Table of contents](../CONTENTS.md) · [Previous chapter](01-git-basics.md) · [Next chapter](03-collaboration.md)
