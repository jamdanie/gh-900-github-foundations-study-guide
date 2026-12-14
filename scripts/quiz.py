"""One-question-at-a-time practice. Python standard library only."""
import argparse
from collections import defaultdict
import json
from pathlib import Path
import random

ROOT = Path(__file__).resolve().parents[1]
DOMAINS = ("basics", "repositories", "collaboration", "modern", "projects", "security", "community")

REVIEW_GUIDES = {
    "basics": "chapters/01-git-basics.md",
    "repositories": "chapters/02-repositories.md",
    "collaboration": "chapters/03-collaboration.md",
    "modern": "chapters/04-modern-development.md",
    "projects": "chapters/05-project-management.md",
    "security": "chapters/06-security-administration.md",
    "community": "chapters/07-community.md",
}


def review_routes(results):
    """Return only missed domains, largest number missed first."""
    return sorted(
        ((domain, answered - right, REVIEW_GUIDES[domain])
         for domain, (right, answered) in results.items() if answered > right),
        key=lambda item: (-item[1], item[0]),
    )


def select_questions(questions, domain=None, limit=None, shuffle=False):
    selected = [q for q in questions if domain is None or q["domain"] == domain]
    if shuffle:
        random.shuffle(selected)
    return selected if limit is None else selected[:limit]


def mixed_round(questions, number):
    """Select one question per domain, ordered by stable question ID."""
    groups = {domain: [] for domain in DOMAINS}
    for question in sorted(questions, key=lambda q: q["id"]):
        groups[question["domain"]].append(question)
    if any(len(group) != 5 for group in groups.values()):
        raise ValueError("Mixed rounds need exactly five questions per domain")
    return [group[number - 1] for group in groups.values()]


def shuffle_choices(question):
    """Keep each explanation paired with its answer text after relabeling."""
    order = list("ABCD")
    random.shuffle(order)
    mapping = dict(zip("ABCD", order))
    return {
        **question,
        "answer": next(new for new, old in mapping.items() if old == question["answer"]),
        **{field: {new: question[field][old] for new, old in mapping.items()}
           for field in ("options", "explanations")},
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--round", type=int, choices=range(1, 6),
                        help="Select one of five seven-domain practice rounds")
    parser.add_argument("--domain", choices=DOMAINS)
    parser.add_argument("--limit", type=int)
    parser.add_argument("--shuffle", action="store_true")
    parser.add_argument("--shuffle-choices", action="store_true",
                        help="Randomize answer positions, including on a retry")
    parser.add_argument("--ids", nargs="+", help="Practice specific question IDs printed after a session")
    parser.add_argument("--retry-missed", action="store_true", help="Repeat missed questions once after the first round")
    args = parser.parse_args(argv)
    if args.limit is not None and args.limit < 1:
        parser.error("--limit must be at least 1")
    questions = json.loads((ROOT / "practice/questions.json").read_text(encoding="utf-8"))
    if args.round is not None:
        if args.ids or args.domain or args.limit is not None:
            parser.error("--round selects a full set. Use it without --ids, --domain or --limit")
        try:
            questions = mixed_round(questions, args.round)
        except ValueError as exc:
            parser.error(str(exc))
        print(f"Mixed round {args.round}/5 | one question per domain")
    if args.ids:
        unknown = set(args.ids) - {q["id"] for q in questions}
        if unknown:
            parser.error("Unknown question IDs: " + ", ".join(sorted(unknown)))
        questions = [q for q in questions if q["id"] in args.ids]
    selected = select_questions(questions, args.domain, args.limit, args.shuffle)
    if not selected:
        parser.error("No questions match this domain and ID selection")
    missed = []
    quit_early = False
    results = defaultdict(lambda: [0, 0])
    print("Original learning checks, not actual exam questions. Q quits.")
    for question in selected:
        if args.shuffle_choices:
            question = shuffle_choices(question)
        print(f"\n{question['id']} [{question['domain']}] {question['question']}")
        for key, value in question["options"].items():
            print(f"{key}. {value}")
        while True:
            try:
                answer = input("Your answer: ").strip().upper()
            except (EOFError, KeyboardInterrupt):
                answer = "Q"
            if answer in ("A", "B", "C", "D", "Q"):
                break
            print("Enter A, B, C, D, or Q.")
        if answer == "Q":
            quit_early = True
            break
        correct = answer == question["answer"]
        if not correct:
            missed.append(question["id"])
        results[question["domain"]][0] += int(correct)
        results[question["domain"]][1] += 1
        print(f"{'Correct' if correct else 'Review this one'}. Answer: {question['answer']}")
        for key, reason in question["explanations"].items():
            print(f"{key}: {reason}")
        print("Key idea:", question["key_idea"])
        print("Source:", question["source"])
    total = sum(value[1] for value in results.values())
    score = sum(value[0] for value in results.values())
    print(f"\nResult: {score}/{total} answered. This is not an exam score prediction.")
    for domain, (right, answered) in sorted(results.items()):
        print(f"{domain}: {right}/{answered}")

    routes = review_routes(results)
    if routes:
        print("\nNext study steps (paths relative to the repository root):")
        for domain, count, guide in routes:
            print(f"{domain}: {count} missed -> {guide}")
        print("Read the guide, try a linked exercise, then explain a changed scenario.")

    if missed:
        print("Missed question IDs:", " ".join(missed))
        print("Review later: python scripts/quiz.py --ids " + " ".join(missed))
        if args.retry_missed and not quit_early:
            print("\nReview round: repeated questions, scored separately from your first attempt.")
            flags = ["--shuffle-choices"] if args.shuffle_choices else []
            main([*flags, "--ids", *missed])


if __name__ == "__main__":
    main()
