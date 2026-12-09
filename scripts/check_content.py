"""Check quiz structure, TSV decks, and local Markdown links/heading anchors.

Uses this repository's inline-link and ATX-heading conventions. Does not fetch
external URLs, parse arbitrary HTML, or determine factual accuracy.
"""
import csv
import json
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
DOMAINS = {"basics", "repositories", "collaboration", "modern", "projects", "security", "community"}
DECKS = {
    "practice/anki.tsv": (35, True),
    "practice/visual-recall.tsv": (10, False),
    "practice/decision-rounds/decision-rounds.tsv": (14, False),
    "practice/checkpoints/recall.tsv": (6, False),
    "practice/github-missions/recall.tsv": (4, False),
}


def validate_questions(questions):
    if not isinstance(questions, list) or not questions:
        return ["Expected a nonempty question list"]
    errors, seen = [], set()
    for index, q in enumerate(questions):
        if not isinstance(q, dict):
            errors.append(f"Question {index + 1}: expected an object")
            continue
        ident = q.get("id")
        if not isinstance(ident, str) or not re.fullmatch(r"GHF-\d{3}", ident):
            errors.append(f"Question {index + 1}: invalid id")
        elif ident in seen:
            errors.append(f"Duplicate id: {ident}")
        else:
            seen.add(ident)
        if not isinstance(q.get("domain"), str) or q["domain"] not in DOMAINS:
            errors.append(f"{ident}: invalid domain")
        for field in ("question", "key_idea", "source"):
            if not isinstance(q.get(field), str) or not q[field].strip():
                errors.append(f"{ident}: missing {field}")
        for field in ("options", "explanations"):
            values = q.get(field)
            if not isinstance(values, dict) or set(values) != set("ABCD"):
                errors.append(f"{ident}: {field} must contain A-D")
            elif any(not isinstance(v, str) or not v.strip() for v in values.values()):
                errors.append(f"{ident}: empty {field}")
        if q.get("answer") not in ("A", "B", "C", "D"):
            errors.append(f"{ident}: invalid answer")
        source = q.get("source")
        if not isinstance(source, str) or not source.startswith("https://"):
            errors.append(f"{ident}: expected HTTPS source")
    return errors


def without_fences(text):
    lines, fence = [], None
    for line in text.splitlines():
        match = re.match(r"^\s*(`{3,}|~{3,})", line)
        if match:
            marker = match.group(1)
            if fence is None:
                fence = marker
            elif marker[0] == fence[0] and len(marker) >= len(fence):
                fence = None
            continue
        if fence is None:
            lines.append(line)
    return "\n".join(lines)


def heading_ids(text):
    ids = set()
    for heading in re.findall(r"^#{1,6}\s+(.+?)\s*#*\s*$", without_fences(text), re.M):
        heading = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", heading)
        base = re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-")
        slug, suffix = base, 0
        while slug in ids:
            suffix += 1
            slug = f"{base}-{suffix}"
        ids.add(slug)
    return ids


def validate_links(root):
    errors = []
    for path in root.rglob("*.md"):
        if ".git" in path.relative_to(root).parts:
            continue
        body = without_fences(path.read_text(encoding="utf-8"))
        for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", body):
            parsed = urlsplit(target)
            if parsed.scheme or parsed.netloc:
                continue
            resolved = (path.parent / unquote(parsed.path)).resolve() if parsed.path else path
            if not resolved.exists():
                errors.append(f"{path.relative_to(root)}: missing local target {target}")
            elif parsed.fragment and resolved.suffix == ".md":
                if unquote(parsed.fragment) not in heading_ids(resolved.read_text(encoding="utf-8")):
                    errors.append(f"{path.relative_to(root)}: missing heading {target}")
    return errors


def validate_deck(path, expected_count, header=False):
    errors = []
    try:
        with path.open(encoding="utf-8", newline="") as stream:
            rows = list(csv.reader(stream, delimiter="\t", strict=True))
    except (OSError, UnicodeError, csv.Error) as exc:
        return [f"{path.name}: {exc}"]
    if header:
        if not rows or rows.pop(0) != ["Front", "Back", "Tags"]:
            errors.append(f"{path.name}: expected Front/Back/Tags header")
    if len(rows) != expected_count:
        errors.append(f"{path.name}: expected {expected_count} cards, got {len(rows)}")
    fronts = set()
    for number, row in enumerate(rows, 2 if header else 1):
        if len(row) != 3 or any(not value.strip() for value in row):
            errors.append(f"{path.name}:{number}: expected three nonempty fields")
            continue
        if row[0] in fronts:
            errors.append(f"{path.name}:{number}: duplicate front")
        fronts.add(row[0])
        if any(not re.fullmatch(r"[\w:-]+", tag) for tag in row[2].split()):
            errors.append(f"{path.name}:{number}: invalid tag")
    return errors


def main():
    try:
        questions = json.loads((ROOT / "practice/questions.json").read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        print(f"Cannot read question bank: {exc}")
        raise SystemExit(1)
    errors = validate_questions(questions) + validate_links(ROOT)
    for name, (count, header) in DECKS.items():
        errors.extend(validate_deck(ROOT / name, count, header))
    discovered = {p.relative_to(ROOT).as_posix() for p in (ROOT / "practice").rglob("*.tsv")}
    for name in discovered - DECKS.keys():
        errors.append(f"Register deck count and header format in DECKS: {name}")
    if errors:
        print("\n".join(errors))
        raise SystemExit(1)
    print(f"Validated {len(questions)} questions, {len(DECKS)} decks "
          f"({sum(count for count, _ in DECKS.values())} cards), and local Markdown files/headings.")


if __name__ == "__main__":
    main()
