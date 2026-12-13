import tempfile
from pathlib import Path
import unittest
from scripts.check_content import validate_questions, validate_deck, validate_links, heading_ids


class ContentTests(unittest.TestCase):
    def test_malformed_bank_returns_errors_without_crashing(self):
        for bank in (None, {}, [], [None], [{"id": [], "domain": [], "source": 4}]):
            with self.subTest(bank=bank):
                self.assertTrue(validate_questions(bank))

    def test_duplicate_heading_suffix_and_code_fence(self):
        self.assertEqual(heading_ids('# Setup\n## Setup\n```md\n# Fake\n```\n'), {'setup', 'setup-1'})

    def test_links_check_files_and_fragments_but_skip_examples(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / 'target.md').write_text('# Setup\n', encoding='utf-8')
            page = root / 'index.md'
            page.write_text('[valid](target.md#setup)\n```md\n[x](missing.md)\n```\n', encoding='utf-8')
            self.assertEqual(validate_links(root), [])
            page.write_text('[bad anchor](target.md#wrong)\n[bad file](missing.md)', encoding='utf-8')
            self.assertEqual(len(validate_links(root)), 2)

    def test_deck_checks_header_count_fields_and_duplicates(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'deck.tsv'
            path.write_text('Front\tBack\tTags\nQuestion\tAnswer\tgh900 basics\n', encoding='utf-8')
            self.assertEqual(validate_deck(path, 1, True), [])
            path.write_text('Question\tAnswer\tgh900\nQuestion\tAnswer\tgh900\n', encoding='utf-8')
            self.assertTrue(any('duplicate' in e for e in validate_deck(path, 2)))
            path.write_text('Question\tAnswer\n', encoding='utf-8')
            self.assertTrue(validate_deck(path, 2, True))


class StudyRouteTests(unittest.TestCase):
    def test_browser_rounds_match_cli_selection(self):
        import json
        import re
        from scripts.quiz import ROOT, mixed_round
        bank = json.loads((ROOT / 'practice/questions.json').read_text(encoding='utf-8'))
        page = (ROOT / 'practice/questions.md').read_text(encoding='utf-8')
        rows = [line for line in page.splitlines() if line.startswith('| ') and '[GHF-' in line]
        self.assertEqual(len(rows), 5)
        for number, row in enumerate(rows, 1):
            self.assertTrue(row.startswith(f'| {number} |'))
            targets = re.findall(r'\[(GHF-\d+)\]\(#([^)]+)\)', row)
            expected = [(q['id'], q['id'].lower() + '--' + q['domain'])
                        for q in mixed_round(bank, number)]
            self.assertEqual(targets, expected)

    def test_chapter_questions_and_deck_tags_match_domain(self):
        import csv
        import json
        import re
        from scripts.quiz import ROOT, REVIEW_GUIDES
        bank = json.loads((ROOT / 'practice/questions.json').read_text(encoding='utf-8'))
        with (ROOT / 'practice/anki.tsv').open(encoding='utf-8', newline='') as stream:
            cards = list(csv.DictReader(stream, delimiter='\t'))
        for domain, guide in REVIEW_GUIDES.items():
            page = (ROOT / guide).read_text(encoding='utf-8')
            targets = re.findall(r'questions\.md#(ghf-\d+--\w+)', page)
            expected = [q['id'].lower() + '--' + domain for q in bank if q['domain'] == domain]
            self.assertCountEqual(targets, expected)
            tag = 'gh900::' + domain
            self.assertIn(f'`{tag}`', page)
            self.assertEqual(sum(tag in card['Tags'].split() for card in cards), len(expected))
