"""
Test cases for the Python quiz chatbot.

Given: A chatbot that asks beginner-level, single-choice Python questions.
When: The user interacts with the chatbot.
Then: Questions are shown, answers are checked, feedback is given, and the user can exit.
"""

import unittest
from unittest.mock import MagicMock

import sys

# Allow importing chatbot from project root
sys.path.insert(0, ".")

from chatbot import (
    get_questions,
    check_answer,
    parse_choice,
    get_feedback,
    format_question,
    run,
    QUESTIONS,
    OPTION_LETTERS,
    EXIT_COMMANDS,
)


class TestPresetQuestions(unittest.TestCase):
    """Chatbot has 4–5 preset questions about Python."""

    def test_there_are_between_four_and_five_questions(self):
        """Given the preset list, when counted, then there are 4 or 5 questions."""
        questions = get_questions()
        self.assertGreaterEqual(
            len(questions),
            4,
            "Chatbot must include at least 4 questions",
        )
        self.assertLessEqual(
            len(questions),
            5,
            "Chatbot must include at most 5 questions",
        )

    def test_each_question_has_required_fields(self):
        """Given any preset question, when inspected, then it has question, options, correct_index."""
        for i, q in enumerate(get_questions()):
            with self.subTest(question_index=i):
                self.assertIn("question", q, "Question must have 'question' text")
                self.assertIn("options", q, "Question must have 'options' list")
                self.assertIn("correct_index", q, "Question must have 'correct_index'")
                self.assertIsInstance(q["options"], list)
                self.assertIsInstance(q["correct_index"], int)

    def test_questions_are_single_choice_with_valid_correct_index(self):
        """Given each question, when checked, then correct_index is within options length."""
        for i, q in enumerate(get_questions()):
            with self.subTest(question_index=i):
                opts = q["options"]
                idx = q["correct_index"]
                self.assertGreaterEqual(idx, 0, "correct_index must be non-negative")
                self.assertLess(idx, len(opts), "correct_index must be valid for options")

    def test_questions_are_about_python(self):
        """Given preset questions, when read, then they are beginner-level Python related."""
        python_related = (
            "python", "function", "list", "len", "loop", "def",
            "**", "output", "sequence", "iterate",
        )
        for q in get_questions():
            text = (q["question"] + " " + " ".join(q["options"])).lower()
            self.assertTrue(
                any(kw in text for kw in python_related),
                f"Question should be Python-related: {q['question'][:50]}...",
            )


class TestAnswerChecking(unittest.TestCase):
    """Chatbot checks user answers correctly."""

    def test_check_answer_returns_true_when_correct(self):
        """Given a question and the correct index, when check_answer is called, then it returns True."""
        q = {"question": "?", "options": ["a", "b", "c"], "correct_index": 1}
        self.assertTrue(check_answer(q, 1))

    def test_check_answer_returns_false_when_incorrect(self):
        """Given a question and wrong index, when check_answer is called, then it returns False."""
        q = {"question": "?", "options": ["a", "b", "c"], "correct_index": 1}
        self.assertFalse(check_answer(q, 0))
        self.assertFalse(check_answer(q, 2))


class TestParseChoice(unittest.TestCase):
    """User input is parsed into a valid choice or exit."""

    def test_letter_a_maps_to_index_zero(self):
        """Given input 'a', when parsed for 4 options, then returns 0."""
        self.assertEqual(parse_choice("a", 4), 0)

    def test_letters_b_c_d_map_to_correct_indices(self):
        """Given inputs b, c, d, when parsed for 4 options, then return 1, 2, 3."""
        self.assertEqual(parse_choice("b", 4), 1)
        self.assertEqual(parse_choice("c", 4), 2)
        self.assertEqual(parse_choice("d", 4), 3)

    def test_one_based_number_parsed_correctly(self):
        """Given input '1' or '2', when parsed, then returns 0 or 1."""
        self.assertEqual(parse_choice("1", 4), 0)
        self.assertEqual(parse_choice("2", 4), 1)

    def test_exit_commands_return_none(self):
        """Given exit, quit, or q, when parsed, then returns None."""
        for cmd in EXIT_COMMANDS:
            with self.subTest(cmd=cmd):
                self.assertIsNone(parse_choice(cmd, 4))
                self.assertIsNone(parse_choice(cmd.upper(), 4))

    def test_invalid_input_returns_none(self):
        """Given invalid input (e.g. 'x', '5' for 4 options), when parsed, then returns None."""
        self.assertIsNone(parse_choice("x", 4))
        self.assertIsNone(parse_choice("5", 4))
        self.assertIsNone(parse_choice("", 4))
        self.assertIsNone(parse_choice("abc", 4))


class TestFeedback(unittest.TestCase):
    """Chatbot provides feedback after each answer."""

    def test_correct_answer_receives_positive_feedback(self):
        """Given a correct answer, when get_feedback is called, then message indicates success."""
        q = {"question": "?", "options": ["a", "b"], "correct_index": 0}
        msg = get_feedback(True, q)
        self.assertIn("correct", msg.lower() or "right" in msg.lower())

    def test_incorrect_answer_receives_correct_option(self):
        """Given an incorrect answer, when get_feedback is called, then correct option is shown."""
        q = {"question": "?", "options": ["wrong", "right"], "correct_index": 1}
        msg = get_feedback(False, q)
        self.assertIn("right", msg)
        self.assertIn("b", msg.lower())


class TestFormatQuestion(unittest.TestCase):
    """Questions are displayed with clear single-choice options."""

    def test_formatted_question_includes_text_and_options(self):
        """Given a question, when formatted, then question text and option letters appear."""
        q = {"question": "What is 1+1?", "options": ["1", "2", "3"], "correct_index": 1}
        out = format_question(q, 0)
        self.assertIn("What is 1+1?", out)
        self.assertIn("a)", out)
        self.assertIn("b)", out)
        self.assertIn("c)", out)
        self.assertIn("1", out)
        self.assertIn("2", out)
        self.assertIn("3", out)


class TestRunLoop(unittest.TestCase):
    """Chatbot runs in a continuous loop and allows exit."""

    def test_exit_command_ends_program(self):
        """Given user types 'exit' at first prompt, when run, then program exits with goodbye."""
        print_calls = []
        run(
            input_fn=MagicMock(side_effect=["exit"]),
            print_fn=print_calls.append,
        )
        output = " ".join(str(c) for c in print_calls)
        self.assertIn("goodbye", output.lower(), "Goodbye message should be printed on exit")

    def test_quit_command_ends_program(self):
        """Given user types 'quit', when run, then program exits."""
        print_calls = []
        input_calls = ["quit"]
        run(
            input_fn=MagicMock(side_effect=input_calls),
            print_fn=print_calls.append,
        )
        self.assertTrue(any("goodbye" in str(c).lower() for c in print_calls))

    def test_correct_answer_receives_feedback_in_loop(self):
        """Given user answers correctly, when run, then correct feedback is printed."""
        print_calls = []
        n = len(get_questions())
        # One full round with one correct answer (b for Q1), then exit
        run(
            input_fn=MagicMock(side_effect=["b"] + ["a"] * (n - 1) + ["n"]),
            print_fn=print_calls.append,
        )
        output = " ".join(str(c) for c in print_calls).lower()
        self.assertIn("correct", output, "Correct answer should produce positive feedback")

    def test_continuous_loop_allows_multiple_questions(self):
        """Given run is started, when user does not exit, then multiple questions are shown."""
        n = len(get_questions())
        # One full round of answers, continue, then one answer in second round and exit
        inputs = ["a"] * n + ["y"] + ["b"] + ["exit"]
        print_calls = []
        run(
            input_fn=MagicMock(side_effect=inputs),
            print_fn=print_calls.append,
        )
        output = " ".join(str(c) for c in print_calls)
        self.assertIn("Q1.", output)
        self.assertIn("Q2.", output)

    def test_invalid_choice_shows_message_then_continues(self):
        """Given user enters invalid choice, when run, then invalid message is shown and flow continues."""
        n = len(get_questions())
        # Invalid 'z', then remaining valid answers for the round, then exit
        inputs = ["z"] + ["b"] * (n - 1) + ["n"]
        print_calls = []
        run(
            input_fn=MagicMock(side_effect=inputs),
            print_fn=print_calls.append,
        )
        output = " ".join(str(c) for c in print_calls).lower()
        self.assertIn("invalid", output, "Invalid choice should be reported")


if __name__ == "__main__":
    unittest.main()
