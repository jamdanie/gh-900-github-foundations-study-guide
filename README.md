# GH-900 GitHub Foundations study guide

The map says Rack 7. The guide says Rack 1. You fix one digit, the checks pass, and a teammate spots a new mistake. Can you find it in [the one-line review](chapters/03-collaboration.md)?

That’s one scene from [Rack 7](chapters/README.md#rack-7), a fictional walkthrough of all seven chapters. Try it in your browser for free. The labs, command references, Anki cards and practice questions are here when you want to go deeper.

## Start here

Pick a question you’d actually ask while working.

- **[I saved it. Why do you still see the old line?](chapters/01-git-basics.md#worked-example)** Read two lines of Git output and decide whether pushing will fix it.
- **[Did my branch delete the schedule?](labs/15-compare-branches.md)** Try the same comparison with two dots and three. Then merge in a disposable folder to see who still has a meeting on Thursday.
- **[Can I trust this quiz command?](chapters/04-modern-development.md#worked-example)** Check a suggested flag and deliberately miss a question to test the retry score.
- **[Why can’t either teammate push?](chapters/06-security-administration.md#worked-example)** Two people report the same problem. Only one needs a different way to access the repository.

For your first edit, start with the [beginner guide](docs/beginner-start-here.md), make a [browser edit](practice/hands-on-challenges/01-browser-edit.md), then try the [beginner checks](practice/beginner-checks.md).

Studying for the exam? Pick a weak topic from the [objective checklist](docs/exam-outline.md). The branch comparison lab, Git recovery exercises and data-center simulations are optional practice.

## Table of contents

| What you need | Open |
| --- | --- |
| Every chapter, lab, and practice collection | [Main directory](CONTENTS.md) |
| A reading order with goals and keywords | [Seven chapters](chapters/README.md) |
| A specific word or feature | [Keyword finder](docs/topic-finder.md) |
| A route suited to your tools and experience | [Learning paths](docs/learning-paths.md) |
| A practical task and its access requirements | [Lab directory](labs/README.md) |
| Commands, AI prompts, and feature comparisons | [Reference directory](docs/README.md) |
| Quiz, scenarios, and all five Anki decks | [Practice directory](practice/README.md) |
| Predict Git changes or filter a Project board | [Three offline games](practice/README.md#offline-games) |
| Free visual tools and optional Steam games | [Visual resources](docs/visual-learning-resources.md) |
| Current exam scope and domain weights | [Objective checklist](docs/exam-outline.md) · [Exam map](docs/exam-map.md) |

## How I passed without dumps

I passed GH-900 using Microsoft Learn, AI-assisted practice, occasional follow-along videos, and Anki flashcards. I did not use exam dumps.

I had AI explain the questions I was studying and ask about the same concepts in different ways. I wanted to understand what the Microsoft Learn practice questions were asking, including why the other answers did not fit. My exam was significantly different from the Learn questions. I attribute much of my success to going deeper into the content instead of only remembering an answer. It also made the material less dry.

Every once in a while, I used a follow-along video and had AI guide me through the setup so I could avoid building bad habits. My Anki cards covered commands, when to use them, how they worked, and the order I would use them. I also studied Projects, boards, timelines, Marketplace, profile settings, and account security.

This repo shares that approach and gives other people exercises to try. The labs are reader practice material, not a claim that I completed every exercise here before my exam. Read [my full study approach](docs/my-study-approach.md), then use the [exam outline](docs/exam-outline.md) to choose a section.

## Run the practice questions

[Choose a mixed round](practice/questions.md#mixed-rounds) or [pair it with a hands-on task](practice/README.md#five-mixed-practice-rounds). Each round includes one question from every chapter.

Install Python 3.11 or newer. Clone or download this repository and open a terminal in its folder. No extra Python packages are required.

```sh
python scripts/quiz.py --domain basics
python scripts/quiz.py --shuffle --shuffle-choices --limit 10 --retry-missed
python scripts/quiz.py --ids GHF-001 GHF-002
```

Use `py` on Windows or `python3` on macOS/Linux if `python` is unavailable. The quiz waits for your answer, explains every choice, and prints missed IDs for later review. A retry is scored separately. Results stay in the terminal; nothing is uploaded or saved.

The bank has 35 original questions, five per domain. It is not exam-weighted or a full mock exam. Use the [practice directory](practice/README.md) for browser questions, flashcard imports, and changed-scenario exercises.

## Check the repository

```sh
python -m unittest discover -s tests -v
python scripts/check_content.py
```

These commands test the teaching scripts and validate question structure, all registered TSV decks, and local Markdown files and heading links. They do not verify external websites or factual accuracy. The same checks run in GitHub Actions.

The repository includes a dev-container configuration and an optional manual environment workflow. That workflow creates a job summary and deployment records; it does not publish an application. Start with local Python if you do not need hosted compute.

## Use it alongside Microsoft Learn

Start with [Microsoft Learn's training](https://learn.microsoft.com/en-us/training/paths/github-foundations/) and the [official GH-900 study guide](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/gh-900). Use the [certification page](https://learn.microsoft.com/en-us/credentials/certifications/github-foundations/) to find the available assessments and learning paths.

Exam outline, Copilot command reference, and listed visual resources reviewed December 9, 2026. See the [coverage review](docs/exam-outline.md#coverage-review) for limits. This is an independent study project, not an official Microsoft or GitHub course.
