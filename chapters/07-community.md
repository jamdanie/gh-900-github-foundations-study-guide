# Chapter 7: Community and contributions

[Table of contents](../CONTENTS.md) · [Previous chapter](06-security-administration.md)

[Rack 7](README.md) · Fictional case 7 of 7

## What would help the next player?

The fictional Rack 7 fix is live. A new player says the guide is still wrong. You find an existing issue about an old copy of the map. The player is using a downloaded PDF.

What would you add to the issue so a maintainer can tell whether the fix reached the PDF?

<details>
<summary>Check your reasoning</summary>

Compare the same step in the current web guide and the download. Record the download link, the edition if visible, the exact step and the wording in each copy. Include only details you actually checked.

For example, if you saw both versions, you could write “The web guide says Rack 7. The PDF linked from that page still says Rack 1 in step two.” That gives the maintainer a specific artifact to inspect before changing the source again.

</details>

<details>
<summary>Both copies agree. A player wants a video. What would you do first?</summary>

Both copies now agree, but the player wants a video walkthrough. Check the project’s contribution guidance and discussion channels before making a video. A question about a new format needs a different conversation from a report about an outdated download.

</details>

## Key terms

| Term | Meaning |
| --- | --- |
| Open source | Software made available under a license permitting specified use, modification, and sharing. |
| InnerSource | Open-source collaboration practices used inside an organization. |
| Marketplace | A place to discover GitHub integrations and actions. |
| Sponsors | A way to financially support eligible open-source contributors. |

## Worked example

**You found a bug. So did someone else, six months ago.**

An open issue says “The first command fails on Windows.” You try it in PowerShell. In this fictional example, `python --version` fails, but `py --version` prints Python 3.12 and `py scripts/quiz.py --help` opens the help text.

Would you open a second issue? Write the comment you’d want to receive if you maintained the guide.

<details>
<summary>Compare your comment</summary>

“On Windows in PowerShell, I couldn’t run `python --version`. The launcher worked with `py --version` and reported Python 3.12. From the repository root, `py scripts/quiz.py --help` displayed the quiz options. Could we list `py` as a Windows alternative?”

Add that evidence to the existing issue if it matches. You’ve checked the help screen. You still haven’t played a round. Read the contribution instructions before proposing a small documentation edit.

</details>

## Where people get confused

Want to hear back about this one issue? Subscribe to its conversation. Star the repository to find it later. Use Watch to choose broader repository notifications. Sponsoring a maintainer is a separate financial decision. If a comment suggests installing a Marketplace app, review its requested permissions and terms before deciding whether you need it.

## Read and try

- [Community and publishing reference](../docs/foundations-reference.md)
- [Marketplace and AI lab](../labs/05-marketplace-and-ai.md)
- [Forks, templates, and Sponsors](../docs/common-decisions.md)
- [Free learning resources](../docs/free-resources.md)

## Learn from a project's contribution route

Explore an open-source learning tool listed in the [visual resource guide](../docs/visual-learning-resources.md). Read its contribution guidance and identify one question you would need answered before proposing a change. Write the proposal in your own notes first. Describe a submitted contribution only if you actually submit one; a game completion is not a contribution to its source repository.

## Practice and review

Quiz questions · [GHF-019](../practice/questions.md#ghf-019--community) · [GHF-020](../practice/questions.md#ghf-020--community) · [GHF-021](../practice/questions.md#ghf-021--community) · [GHF-034](../practice/questions.md#ghf-034--community) · [GHF-035](../practice/questions.md#ghf-035--community)

[Try it · Contribution route](../practice/decision-rounds/community.md) · [Anki import](../practice/README.md#anki-import) · Main deck tag `gh900::community`

How would the contribution process change inside a private organization?

Describe a documentation contribution you could make without claiming you already completed it. Explain how you would keep the change focused and verify the result.

Run five questions from the guide’s top folder with `python scripts/quiz.py --domain community`. Save a missed idea in your [review log](../practice/review-log.md).

## Follow-up: make your contribution easy to use

Choose whether a reader needs an overview, detailed documentation, a snippet, or a website with the [publishing comparison](../docs/choose-a-publishing-feature.md). Before proposing a new publishing format, check the project's existing approach. A focused correction in its current documentation may solve the reader's problem without adding another site to maintain.

## Test the decision in a new situation

[Try two more scenarios](../practice/decision-rounds/community.md) · [Review the answers in Anki](../practice/decision-rounds/README.md)

[Table of contents](../CONTENTS.md) · [Previous chapter](06-security-administration.md)
