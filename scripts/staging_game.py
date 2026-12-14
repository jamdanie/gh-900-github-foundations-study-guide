"""Predict Git's short status for one ordinary tracked text file."""
import argparse
import random

CODES = {"A": "  ", "B": " M", "C": "M ", "D": "MM"}
STATES = [
    ("Online", "Online", "Offline"),
    ("Online", "Offline", "Offline"),
    ("Online", "Offline", "Unknown"),
    ("Online", "Offline", "Online"),
    ("Offline", "Offline", "Offline"),
]


def status_code(head, index, working):
    return ("M" if head != index else " ") + ("M" if index != working else " ")


def play(states):
    print("Each row is a complete one-line version of report.txt.")
    print("A clean | B unstaged only | C staged only | D both | Q quit")
    score = total = 0
    for head, index, working in states:
        print(f"\nLast commit   {head}\nStaged copy   {index}\nWorking file  {working}")
        while True:
            try:
                choice = input("Which changes will Git report? ").strip().upper()
            except (EOFError, KeyboardInterrupt):
                choice = "Q"
            if choice in CODES or choice == "Q":
                break
            print("Enter A, B, C, D or Q.")
        if choice == "Q":
            break
        code = status_code(head, index, working)
        total += 1
        correct = CODES[choice] == code
        score += int(correct)
        print("Correct." if correct else "Review the two comparisons.")
        print(f"git status --short would show '{code} report.txt'" if code.strip()
              else "No status line for this file.")
        print("git diff --staged:", f"{head} -> {index}" if head != index else "no change")
        print("git diff:", f"{index} -> {working}" if index != working else "no change")
        if head == working != index:
            print("The working file matches the last commit, but the staged copy differs from both.")
    print(f"Result: {score}/{total} answered.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--shuffle", action="store_true", help="Change case order")
    args = parser.parse_args()
    cases = STATES.copy()
    if args.shuffle:
        random.shuffle(cases)
    play(cases)
