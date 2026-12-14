"""Predict which fictional Project rows remain visible. Runs entirely offline."""
import argparse
import csv
from pathlib import Path
import random

DATA = Path(__file__).resolve().parents[1] / "practice/github-missions/sample-items.csv"
ROUNDS = [
    (("documentation",), None),
    (("documentation",), "In progress"),
    (("documentation", "bug"), None),
    (("design",), "Todo"),
    ((), "In progress"),
    (("bug", "design"), "Done"),
]


def load_items(path=DATA):
    with path.open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != ["Title", "Label", "Status"]:
            raise ValueError("Expected Title,Label,Status columns")
        rows = list(reader)
    if not rows or any(None in row or not all(v and v.strip() for v in row.values())
                       for row in rows):
        raise ValueError("Each item needs a title, label and status")
    return rows


def reasons(row, labels, status):
    exclusions = []
    if labels and row["Label"] not in labels:
        exclusions.append("label is " + row["Label"])
    if status and row["Status"] != status:
        exclusions.append("status is " + row["Status"])
    return exclusions


def play(rows, rounds, retry=False):
    mistakes = []
    print("Pick every visible row. Enter numbers separated by spaces, none, or q.")
    for number, row in enumerate(rows, 1):
        print(f"{number}. {row['Title']} | {row['Label']} | {row['Status']}")
    correct = attempted = 0
    numbers = {str(i) for i in range(1, len(rows) + 1)}
    for labels, status in rounds:
        query = []
        if labels:
            query.append("label:" + ",".join(labels))
        if status:
            query.append(f'status:"{status}"')
        print("\nFilter:", " ".join(query))
        while True:
            try:
                answer = input("Visible rows? ").strip().lower()
            except (EOFError, KeyboardInterrupt):
                answer = "q"
            if answer == "q":
                print(f"Stopped. {correct}/{attempted} correct.")
                return
            selected = set() if answer == "none" else set(answer.split())
            if answer and selected <= numbers:
                break
            print("Use valid row numbers separated by spaces, none, or q.")
        attempted += 1
        missed = False
        for i, row in enumerate(rows, 1):
            excluded = reasons(row, labels, status)
            if str(i) in selected and excluded:
                print(f"Remove {i} ({row['Title']}) because " + " and ".join(excluded))
                missed = True
            elif str(i) not in selected and not excluded:
                print(f"Include {i} ({row['Title']}). It matches every active field.")
                missed = True
        if missed:
            mistakes.append((labels, status))
        else:
            correct += 1
            print("Correct.")
    print(f"Finished. {correct}/{attempted} correct.")
    if retry and mistakes:
        print("Review round. Only missed filters count toward this separate score.")
        play(rows, mistakes)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--shuffle", action="store_true", help="Shuffle rows and filters")
    parser.add_argument("--retry-missed", action="store_true",
                        help="Replay missed filters once with a separate score")
    args = parser.parse_args()
    try:
        items = load_items()
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))
    rounds = ROUNDS.copy()
    if args.shuffle:
        random.shuffle(items)
        random.shuffle(rounds)
    play(items, rounds, retry=args.retry_missed)
