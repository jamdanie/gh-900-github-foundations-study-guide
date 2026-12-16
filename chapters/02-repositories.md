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

A reader finds a confusing setup step. The README explains the setup, while CONTRIBUTING explains how to submit a correction. If ownership rules apply to that path, CODEOWNERS can identify the relevant reviewers. Requiring their approval also needs the appropriate repository rule.

## Where people get confused

A file that identifies reviewers and a rule that requires approval are different. Similarly, public visibility is not a substitute for a license. Read LICENSE for reuse terms instead of assuming every public project allows unrestricted reuse.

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
