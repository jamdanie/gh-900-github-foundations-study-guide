"""Practice the seven fictional Rack 7 cases straight from the chapters."""
import argparse
import re
import textwrap

if __package__:
    from .quiz import ROOT, REVIEW_GUIDES
else:
    from quiz import ROOT, REVIEW_GUIDES


def read_case(path):
    page = path.read_text(encoding="utf-8")
    opening = page.split("## Key terms", 1)[0]
    prompt, *reveals = opening.split("<details>")
    if "## " not in prompt or len(reveals) != 2:
        raise ValueError(f"{path.name} needs a question and two reveals")
    parts = [prompt.split("## ", 1)[1].strip()]
    for reveal in reveals:
        label, marker, body = reveal.partition("</summary>")
        text, end, _ = body.partition("</details>")
        if not marker or not end or not text.strip():
            raise ValueError(f"Check the answer markup in {path.name}")
        if len(parts) == 2:
            parts.append(label.partition("<summary>")[2].strip())
        parts.append(text.strip())
    return parts


def show(text):
    for line in re.sub(r"`|\*\*", "", text).splitlines():
        print(textwrap.fill(line, width=76, subsequent_indent="  " if line.startswith("- ") else ""))


def choose(prompt, options):
    while True:
        try:
            choice = input(prompt).strip().lower()
        except (EOFError, KeyboardInterrupt):
            return "q"
        if choice == "q" or choice in options:
            return choice
        print("Try one of the choices shown, or Q to quit.")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    chapters = list(REVIEW_GUIDES.values())
    parser.add_argument("cases", nargs="*", type=int, help="Case numbers from 1 to 7, in play order")
    args = parser.parse_args(argv)
    numbers = list(dict.fromkeys(args.cases)) or list(range(1, len(chapters) + 1))
    if any(n < 1 or n > len(chapters) for n in numbers):
        parser.error("Choose cases 1 through 7.")
    print("Rack 7 | Fictional case practice. Think aloud or write privately. Q stops.")
    revisit = []
    for index, number in enumerate(numbers):
        path = chapters[number - 1]
        try:
            prompt, answer, change, twist = read_case(ROOT / path)
        except (OSError, ValueError) as exc:
            parser.error(f"Keep the chapters folder with the scripts. {exc}")
        print(f"\nCase {number} | {path}")
        show(prompt)
        if choose("Enter to check your reasoning: ", ("",)) == "q":
            revisit.extend(numbers[index:])
            break
        show(answer)
        show("\n" + change)
        if choose("Enter to compare your answer: ", ("",)) == "q":
            revisit.extend(numbers[index:])
            break
        show(twist)
        choice = choose("Could you explain both outcomes? [Y]es / [R]evisit / [Q]uit: ", ("y", "r"))
        if choice == "q":
            revisit.extend(numbers[index:])
            break
        if choice == "r":
            revisit.append(number)
    if revisit:
        print("Next session: python scripts/rack7.py", *revisit)
    else:
        print("Finished. Try a mixed round with python scripts/quiz.py --round 1")


if __name__ == "__main__":
    main()
