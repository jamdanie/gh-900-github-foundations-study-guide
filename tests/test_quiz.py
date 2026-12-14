import copy
import json
from pathlib import Path
import unittest
from scripts.check_content import validate_questions
from scripts.quiz import select_questions

QUESTIONS = json.loads((Path(__file__).resolve().parents[1] / "practice/questions.json").read_text())


class QuizTests(unittest.TestCase):
    def test_domain_filter_excludes_other_domains(self):
        result = select_questions(QUESTIONS, domain="security")
        self.assertEqual({q["id"] for q in result}, {q["id"] for q in QUESTIONS if q["domain"] == "security"})
        self.assertTrue(result)
        self.assertTrue(all(q["domain"] == "security" for q in result))

    def test_limit_keeps_source_data_intact(self):
        original = copy.deepcopy(QUESTIONS)
        self.assertEqual(len(select_questions(QUESTIONS, limit=2, shuffle=True)), 2)
        self.assertEqual(QUESTIONS, original)

    def test_duplicate_id_is_rejected(self):
        self.assertTrue(validate_questions([QUESTIONS[0], QUESTIONS[0]]))

    def test_missing_wrong_answer_explanation_is_rejected(self):
        bad = copy.deepcopy(QUESTIONS[0])
        del bad["explanations"]["A"]
        self.assertTrue(validate_questions([bad]))

    def test_invalid_answer_is_rejected(self):
        bad = copy.deepcopy(QUESTIONS[0])
        bad["answer"] = "E"
        self.assertTrue(validate_questions([bad]))


class QuizCliTests(unittest.TestCase):
    def run_quiz(self, *args, answers=''):
        import subprocess
        import sys
        script = Path(__file__).resolve().parents[1] / 'scripts/quiz.py'
        return subprocess.run([sys.executable, str(script), *args], input=answers,
                              capture_output=True, text=True, cwd=script.parent)

    def test_selected_question_retries_once_and_separates_scores(self):
        run = self.run_quiz('--ids', 'GHF-001', '--retry-missed', answers='A\nB\n')
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertIn('Result: 0/1', run.stdout)
        self.assertIn('Result: 1/1', run.stdout)
        self.assertEqual(run.stdout.count('Review round:'), 1)
        self.assertIn('Missed question IDs: GHF-001', run.stdout)

    def test_invalid_input_does_not_consume_question(self):
        run = self.run_quiz('--ids', 'GHF-001', answers='wrong\nB\n')
        self.assertIn('Enter A, B, C, D, or Q.', run.stdout)
        self.assertIn('Result: 1/1', run.stdout)

    def test_quit_and_eof_do_not_start_review(self):
        for answers in ('A\nQ\n', 'A\n'):
            run = self.run_quiz('--limit', '2', '--retry-missed', answers=answers)
            self.assertEqual(run.returncode, 0)
            self.assertNotIn('Review round:', run.stdout)
            self.assertIn('Result: 0/1', run.stdout)

    def test_invalid_selection_is_actionable(self):
        for args in (('--ids', 'GHF-999'), ('--ids', 'GHF-001', '--domain', 'security'), ('--limit', '0')):
            run = self.run_quiz(*args)
            self.assertEqual(run.returncode, 2)
            self.assertNotIn('Traceback', run.stderr)


class ReviewRouteTests(unittest.TestCase):
    def test_only_missed_domains_are_prioritized(self):
        from scripts.quiz import review_routes
        routes = review_routes({"basics": [1, 3], "security": [0, 1], "modern": [2, 2]})
        self.assertEqual([(d, n) for d, n, _ in routes], [("basics", 2), ("security", 1)])

    def test_empty_or_perfect_session_has_no_remediation(self):
        from scripts.quiz import review_routes
        self.assertEqual(review_routes({}), [])
        self.assertEqual(review_routes({"basics": [1, 1]}), [])

    def test_every_domain_has_an_existing_guide(self):
        from scripts.quiz import DOMAINS, REVIEW_GUIDES, ROOT
        self.assertEqual(set(DOMAINS), set(REVIEW_GUIDES))
        self.assertTrue(all((ROOT / path).is_file() for path in REVIEW_GUIDES.values()))

    def test_cli_prints_relevant_route(self):
        run = QuizCliTests().run_quiz('--ids', 'GHF-001', answers='A\n')
        self.assertIn('basics: 1 missed -> chapters/01-git-basics.md', run.stdout)
        self.assertNotIn('chapters/06-security-administration.md', run.stdout)


class MixedRoundTests(unittest.TestCase):
    def test_five_rounds_cover_bank_once_even_after_reordering(self):
        from scripts.quiz import DOMAINS, mixed_round
        ids = []
        for number in range(1, 6):
            group = mixed_round(QUESTIONS, number)
            self.assertEqual(group, mixed_round(reversed(QUESTIONS), number))
            self.assertEqual([q["domain"] for q in group], list(DOMAINS))
            ids.extend(q["id"] for q in group)
        self.assertCountEqual(ids, [q["id"] for q in QUESTIONS])

    def test_round_rejects_partial_selection_and_out_of_range(self):
        for args in (("--round", "0"), ("--round", "6"), ("--round", "1", "--limit", "2"),
                     ("--round", "1", "--domain", "modern"), ("--round", "2", "--ids", "GHF-001")):
            run = QuizCliTests().run_quiz(*args)
            self.assertEqual(run.returncode, 2)

    def test_round_retry_contains_only_misses(self):
        from scripts.quiz import mixed_round
        group = mixed_round(QUESTIONS, 1)
        answers = ["A"] + [q["answer"] for q in group[1:]] + ["B"]
        run = QuizCliTests().run_quiz("--round", "1", "--retry-missed", answers="\n".join(answers))
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertIn("Result: 6/7", run.stdout)
        self.assertIn("Result: 1/1", run.stdout)
        self.assertEqual(run.stdout.count("GHF-001 [basics]"), 2)


class ChoiceShuffleTests(unittest.TestCase):
    def test_all_permutations_preserve_answers_and_explanations(self):
        from itertools import permutations
        from unittest.mock import patch
        from scripts.quiz import shuffle_choices
        original = copy.deepcopy(QUESTIONS)
        for order in permutations("ABCD"):
            with patch("scripts.quiz.random.shuffle", lambda items: items.__setitem__(slice(None), order)):
                for q in QUESTIONS:
                    shown = shuffle_choices(q)
                    self.assertEqual(shown["options"][shown["answer"]], q["options"][q["answer"]])
                    for letter, old in zip("ABCD", order):
                        self.assertEqual(shown["options"][letter], q["options"][old])
                        self.assertEqual(shown["explanations"][letter], q["explanations"][old])
        self.assertEqual(QUESTIONS, original)

    def test_retry_scores_the_new_letter(self):
        from contextlib import redirect_stdout
        from io import StringIO
        from unittest.mock import patch
        from scripts.quiz import main
        orders = iter(["ABCD", "BACD"])
        output = StringIO()
        with patch("scripts.quiz.random.shuffle", lambda a: a.__setitem__(slice(None), next(orders))), \
                patch("builtins.input", side_effect=["A", "A"]), redirect_stdout(output):
            main(["--ids", "GHF-001", "--shuffle-choices", "--retry-missed"])
        self.assertIn("Result: 0/1", output.getvalue())
        self.assertIn("Result: 1/1", output.getvalue())
