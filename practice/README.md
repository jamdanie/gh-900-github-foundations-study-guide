# Practice guide

[Main contents](../CONTENTS.md) · [Keyword finder](../docs/topic-finder.md) · [Review log](review-log.md)

Choose one format for a session. Explain your answer before reading the solution, then try a changed situation. These are original exercises, not recalled exam questions.

## Choose a practice format

| Goal | Open |
| --- | --- |
| Follow one fix through all seven chapters | [Rack 7 in the browser](../chapters/README.md#rack-7) or [play offline](#play-rack-7) |
| Learn the first steps | [Eight beginner checks](beginner-checks.md) |
| Answer one question at a time | [35 browser questions](questions.md) or the CLI below |
| Compare feature choices | [Seven decision rounds](decision-rounds/README.md), 14 questions |
| Explain a changed situation | [Ten scenarios](scenario-workbook.md) |
| Review a short concept | [Thirty topic cards](cards/README.md) |
| Complete a practical task | [Eight hands-on challenges](hands-on-challenges/README.md) |
| Read visual evidence | [Six visual drills](visual-drills/README.md) |
| Improve a report or handoff | [Six documentation workshops](workshop/README.md) |
| Plan and review GitHub work | [Four GitHub missions](github-missions/README.md), with a Project dataset |
| Apply a workflow without a game | [Fictional simulation](simulation-case-study.md) and [worked review](worked-simulation-review.md) |
| Connect a chapter to an activity | [Seven visual missions](visual-missions.md) |
| Choose a resource and finish condition | [Learning routes](choose-your-learning-route.md) |
| Investigate an unexpected result | [Eight troubleshooting challenges](troubleshooting-challenges.md) |
| Explain what you actually observed | [Learning evidence](learning-evidence.md) |

## Play Rack 7

Use the [chapter pages](../chapters/README.md#rack-7) on a phone or run the same cases in a terminal. For the terminal version, download the whole guide and open its top folder. Use Python 3.11 or newer. On Windows you can substitute `py` for `python`.

```sh
python scripts/rack7.py
```

Say your answer aloud before pressing Enter. Read the explanation, then try the changed question. Choose **Y** if you can explain both decisions or **R** to revisit the case. **Q** stops and prints a command for marked and unfinished cases. Copy that command into your notes before closing the terminal. The script stores nothing.

Want a shorter session? Compare a human review, a passing check and a blocked merge with `python scripts/rack7.py 3 4 6`. Afterwards, explain which of those three tells you whether the sentence in the guide is true.

## Offline games

After downloading the guide, open a terminal in the folder containing `scripts`. Use Python 3.11+ for the games. No GitHub account or paid software is needed.

| What do you want to figure out? | Play | How to check your understanding |
| --- | --- | --- |
| Which edit will the next commit save? | [Staging, five cases](staging-lab/README.md#play-the-staging-game) | Explain how one file can have both staged and unstaged edits. |
| Why does my file look old after a fetch? | [Remote copies, four turns](remote-lab/README.md#play-the-remote-game) · also needs Git 2.28+ | Point to the two different versions the reader can see after fetching. |
| Why did a task disappear from my board? | [Project filters, six rounds](github-missions/03-read-a-filtered-board.md#play-offline) | Identify the exact filter condition that excluded the row. |

Start with staging if local commits are new to you. Try remote copies next to see how another person gets that commit. Project filters can be played separately. Without Python, use the [remote prediction table](remote-lab/README.md#play-the-remote-game) or work through the [board rows](github-missions/03-read-a-filtered-board.md) by hand.

## Connected hands-on routes

Start with [learning paths](../docs/learning-paths.md). These local Git exercises need Git and a terminal but no game or GitHub login:

| Question | Lab |
| --- | --- |
| What will my commit contain? | [Staging](staging-lab/README.md) |
| Which repository copy changed? | [Offline remotes](remote-lab/README.md) |
| How do I reverse a committed mistake? | [Revert](revert-lab/README.md) |
| How do I pause unfinished work? | [Stash](stash-lab/README.md) |
| Why is an ignored file still tracked? | [Ignore rules](ignore-lab/README.md) |
| Which content belongs to a version? | [Tags](tag-lab/README.md) |

These detailed command exercises support understanding; their individual flags are not separate exam objectives.

## Multiple-choice practice

Use Python 3.11 or newer from the repository root:

```sh
python scripts/quiz.py --domain basics
python scripts/quiz.py --shuffle --limit 10 --retry-missed
python scripts/quiz.py --ids GHF-001 GHF-002
```

Use `py` or `python3` if needed. No packages need installing. Enter A, B, C, or D; Q quits. Invalid input asks again without scoring the question. End-of-input also quits cleanly.

The program explains every option and prints results by domain plus missed IDs. It also prints chapter paths for domains you missed, ordered by the number missed. These paths are relative to the repository root; open the matching chapter locally or through the chapter directory. A perfect or unanswered session produces no remediation list. Copy those IDs into `--ids` for a later session. `--retry-missed` repeats only your missed questions once, after you complete the first round, with a separate score. Quitting skips that round. Seeing the same answer again is recall practice, not independent evidence of readiness.

Domain values: `basics`, `repositories`, `collaboration`, `modern`, `projects`, `security`, `community`. You can combine IDs and a domain; a selection with no matches reports an error. `--limit` must be positive. Use `--shuffle` for question order and `--shuffle-choices` for answer positions. Combine them for both. The retry draws a fresh order when choice shuffling is enabled, so a letter can change or stay the same by chance. Compare the answer text with the browser guide or Anki, where letters stay fixed. Nothing is saved or uploaded.

The bank contains five questions per domain, 35 total. It is not weighted like the exam. For browser reading, use [questions and explanations](questions.md).

## Anki import

| Deck | Cards | Header row? | Review instructions |
| --- | --- | --- | --- |
| [Main quiz](anki.tsv) | 35 | Yes: Front, Back, Tags | Full questions, all choices, explanations, and sources |
| [Visual recall](visual-recall.tsv) | 10 | No | [Short-answer guide](visual-recall.md) |
| [Decision rounds](decision-rounds/decision-rounds.tsv) | 14 | No | [Round directory](decision-rounds/README.md) |
| [Lab checkpoints](checkpoints/recall.tsv) | 6 | No | [Checkpoint directory](checkpoints/README.md) |
| [GitHub missions](github-missions/recall.tsv) | 4 | No | [Mission directory](github-missions/README.md) |

Download the raw TSV, not the GitHub webpage. Import as tab-separated UTF-8 text with a Basic note type. Map column 1 to Front, column 2 to Back, and column 3 to Tags. Enable HTML in fields so line breaks and emphasis display correctly. For the main quiz, exclude the header row if the importer does not recognize it. Check the preview and expected count before importing. Separate decks make the sets easier to review independently.

The five files contain 69 cards in total. Their counts are checked automatically. Content overlaps intentionally across learning formats; these are not 69 unique exam objectives.

## Review what you missed

Explain which requirement changes the decision, use the linked guide or lab, and record one result in the [review log](review-log.md). For AI-policy and managed-account decisions, try the worked checks in the [Copilot guide](../docs/copilot-prompts.md#check-your-decision) and [account reference](../docs/foundations-reference.md#managed-account-check).

## Validation for contributors

Run `python -m unittest discover -s tests -v` and `python scripts/check_content.py`. The validator covers the JSON question schema, TSV field/count/tag structure, duplicate fronts within each deck, and local inline Markdown links and ATX heading anchors. It skips fenced examples. It is not a general Markdown parser or an external-link/factual checker. Register a new TSV's count and header setting in `DECKS` in the checker.

## Five mixed practice rounds

Run `python scripts/quiz.py --round 1 --retry-missed` from the repository root. Each round gives you one question from each of the seven domains. Choose rounds 1 through 5 in order to cover the 35 questions once before retries. You pick the number yourself, so missing a day never skips material. Add `--shuffle` to change the order within a round. Use `--domain`, `--limit`, or `--ids` separately for focused review.

After each round, use the first missed chapter in the summary. If you answered everything correctly, try the challenge below without notes.

| Round | Practice task | How to check your work |
| --- | --- | --- |
| 1 | [Stage one file](staging-lab/README.md) | Point to a line saved locally but absent from the staged version. |
| 2 | [Review a change](hands-on-challenges/03-review-the-diff.md) | Quote the claim the evidence fails to support and propose a narrower sentence. |
| 3 | [Filter the board](github-missions/03-read-a-filtered-board.md) | Explain why each hidden row disappears, then clear the filter. |
| 4 | [Read a workflow result](github-missions/04-artifact-or-cache.md) | Name the commit a report covers and what needs rechecking after an edit. |
| 5 | [Choose a contribution route](github-missions/01-fork-or-template.md) | Change the goal from a personal notebook to an upstream correction and explain your new choice. |

Write the round number and one missed ID in your [review log](review-log.md). The quiz keeps no history. If you stop midway, rerun the same round or select the remaining IDs from the [browser index](questions.md#mixed-rounds).

## A repeatable daily session

1. Choose a weak domain and answer a short set before opening explanations.
2. Follow the chapter path printed for a missed domain and complete one linked exercise.
3. Explain what changed and what evidence supports the result in your review log.
4. Retry the missed IDs later. Use a changed scenario to check whether you understand the decision.

For example, `python scripts/quiz.py --domain basics --limit 3` starts a short Git session. If you miss a question, the summary points to the basics chapter. An immediate retry can reinforce recall; it does not establish exam readiness.

Commit a corrected explanation, completed exercise, or useful test when you have work worth sharing. A day spent reviewing can still be useful without a repository change. The quiz does not create commits or upload learning records.
