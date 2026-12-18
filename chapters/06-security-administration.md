# Chapter 6: Security and administration

[Table of contents](../CONTENTS.md) · [Previous chapter](05-project-management.md) · [Next chapter](07-community.md)

[Rack 7](README.md) · Fictional case 6 of 7

## Why is the merge button blocked?

In the fictional Rack 7 project, you signed in, pushed a branch and opened a pull request. The tests passed. The merge box says one approving review is required. A teammate left a comment saying “Looks good.”

Which step is missing? Would asking for administrator access help solve the team’s actual problem?

<details>
<summary>Check your reasoning</summary>

Check the review decision. A friendly comment can be useful feedback, but the rule asks for an approval. Ask an eligible reviewer to read the change and submit an approving review if satisfied. Check the merge box again for any remaining requirements.

Signing in establishes identity. Pushing the branch shows you could write there. Neither tells you whether the target branch’s review rule is satisfied.

</details>

<details>
<summary>The push itself fails. What would you check first?</summary>

The same person can sign in but can’t push a new branch at all. Check which account Git is using, the destination repository, the person’s access and any applicable branch restrictions. An approving review won’t fix a failed push.

</details>

## Key terms

| Term | Meaning |
| --- | --- |
| Authentication | Verifying identity during access. |
| Authorization | Deciding what an identity may do. |
| Team | An organization group used for collaboration and access management. |
| Branch rule | A configured condition governing changes to matching branches. |

## Worked example

**Two people sign in successfully. Both say they can’t push.**

- Jo has Read access to the organization’s repository and tries to push a new branch there.
- Lee just pushed a topic branch to the same repository. A rule requires a pull request for changes to `main`, and Lee can’t bypass it.

Would you give both people the same instructions?

<details>
<summary>Work through each ticket</summary>

Jo needs a permitted way to contribute. If the project allows forks, Jo can push to a personal fork and propose a pull request back to the original. If direct collaboration is required, ask the maintainer to review Jo’s repository role.

Lee already has a branch on the remote. Open a pull request from that branch into `main` and check the remaining review and test requirements.

</details>

## Where people get confused

Signing in establishes identity. The repository role determines what that identity can do, and rules can further restrict a particular branch. Changing two-factor authentication won’t resolve either ticket. Neither task calls for organization ownership.

## Read and try

- [Teams and access lab](../labs/04-team-management.md)
- [2FA, OAuth, and account settings](../labs/06-profile-and-security.md)
- [Accounts, visibility, and roles](../docs/foundations-reference.md)
- [Security tool comparisons](../docs/insights-and-security-tools.md)
- [Managed users and branch requirements](../docs/common-decisions.md)

## Practice access decisions on paper first

Use fictional requests: one person needs to read documentation and another needs to propose an edit on a repository branch. Explain the appropriate access for each using [the team lab](../labs/04-team-management.md). This mission does not require changing anyone's permissions. Keep credentials out of screenshots and follow the [evidence guide](../practice/learning-evidence.md).

## Practice and review

Quiz questions · [GHF-016](../practice/questions.md#ghf-016--security) · [GHF-017](../practice/questions.md#ghf-017--security) · [GHF-018](../practice/questions.md#ghf-018--security) · [GHF-032](../practice/questions.md#ghf-032--security) · [GHF-033](../practice/questions.md#ghf-033--security)

[Try it · Access scope](../practice/decision-rounds/security.md) · [Anki import](../practice/README.md#anki-import) · Main deck tag `gh900::security`

Which requested permissions can you remove while still completing the task?

Explain why an exposed token needs to be revoked or rotated even after its visible text is deleted. Then explain why giving someone Admin access is not a routine fix for every access problem.

Run five questions from the guide’s top folder with `python scripts/quiz.py --domain security`. Save a missed idea in your [review log](../practice/review-log.md).

## Test the decision in a new situation

[Try two more scenarios](../practice/decision-rounds/security.md) · [Review the answers in Anki](../practice/decision-rounds/README.md)

[Table of contents](../CONTENTS.md) · [Previous chapter](05-project-management.md) · [Next chapter](07-community.md)
