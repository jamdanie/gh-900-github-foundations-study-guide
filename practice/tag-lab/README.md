# Follow a tagged version while the branch changes

[Main contents](../../CONTENTS.md) · [Learning paths](../../docs/learning-paths.md)

Create two small commits and one annotated tag. Compare the original report with a later clarification. This is supporting Git practice for the study guide, not an additional exam domain or recalled exam question.

You need Git, a Bash terminal (Git Bash on Windows works), configured author identity, and a new local practice folder. No game, network connection, GitHub account, or paid resource is required. Start with the [staging lab](../staging-lab/README.md) if add and commit are unfamiliar.

| Step | Topic | What you will be able to explain |
| --- | --- | --- |
| 1 | [Create the first snapshot](01-first-snapshot.md) | Save an observation as a commit |
| 2 | [Name the committed version](02-name-the-version.md) | Give a committed version a readable name |
| 3 | [Continue working after the tag](03-move-the-branch.md) | Tell a moving branch from a tag |
| 4 | [Compare the old and current report](04-compare-the-files.md) | Inspect two versions without switching files |
| 5 | [Write an accurate version summary](05-explain-the-change.md) | Match release notes to included content |
| 6 | [Check your understanding](06-check-your-understanding.md) | Apply the commands to a different observation |

## Command dictionary

| Command | Plain meaning | When and why |
| --- | --- | --- |
| `git tag -a study-v1 -m "First observation checkpoint"` | Name the current commit with an annotation | Preserve a readable reference before continuing |
| `git tag --list` | List local tag names | Check whether the checkpoint exists |
| `git show --no-patch study-v1` | Inspect tag and commit information | Identify what the checkpoint refers to |
| `git show study-v1:report.txt` | Print the file from the tagged version | Read older content without replacing your file |
| `git diff study-v1 HEAD -- report.txt` | Compare the two committed file versions | Explain exactly what changed |
| `git log --oneline study-v1..HEAD` | List later reachable commits outside the tag's history | Review the work after the checkpoint |

If output opens in a pager, press `q` to return to the terminal. Complete the steps in order in the same repository. Do not force-move a tag to make an unexpected result disappear; inspect the history first.

## Sources and related practice

[Git tag manual](https://git-scm.com/docs/git-tag) · [Git show manual](https://git-scm.com/docs/git-show) · [Git diff manual](https://git-scm.com/docs/git-diff) · [Git revisions](https://git-scm.com/docs/gitrevisions) · [Tags and release notes](../../docs/tags-and-release-notes.md) · [Visual learning resources](../../docs/visual-learning-resources.md)
