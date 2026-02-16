"""
Python quiz chatbot: asks single-choice questions, checks answers, provides feedback.
Runs in a loop until the user chooses to exit.
"""

from typing import TypedDict

OPTION_LETTERS = "abcd"
EXIT_COMMANDS = ("exit", "quit", "q")


class Question(TypedDict):
    """Single-choice question with text, options, and correct option index."""

    question: str
    options: list[str]
    correct_index: int


QUESTIONS: list[Question] = [
    {
        "question": "What keyword is used to define a function in Python?",
        "options": ["func", "def", "function", "define"],
        "correct_index": 1,
    },
    {
        "question": "Which of the following is used to create a list in Python?",
        "options": ["()", "[]", "{}", "<>"],
        "correct_index": 1,
    },
    {
        "question": "What is the output of 2 ** 3?",
        "options": ["6", "8", "9", "5"],
        "correct_index": 1,
    },
    {
        "question": "Which loop is used to iterate over a sequence in Python?",
        "options": ["while", "for", "repeat", "loop"],
        "correct_index": 1,
    },
    {
        "question": "What does the len() function do?",
        "options": [
            "Returns the type of an object",
            "Returns the length of an object",
            "Converts to integer",
            "Rounds a number",
        ],
        "correct_index": 1,
    },
]


def get_questions() -> list[Question]:
    """Return the list of preset questions."""
    return list(QUESTIONS)


def parse_choice(user_input: str, num_options: int) -> int | None:
    """
    Parse user input into an option index (0-based).
    Accepts a letter (a, b, c, d) or 1-based number. Returns None if invalid.
    """
    if not user_input:
        return None
    raw = user_input.strip().lower()
    if raw in EXIT_COMMANDS:
        return None
    if len(raw) == 1 and raw in OPTION_LETTERS:
        idx = OPTION_LETTERS.index(raw)
        return idx if idx < num_options else None
    try:
        one_based = int(raw)
        if 1 <= one_based <= num_options:
            return one_based - 1
    except ValueError:
        pass
    return None


def check_answer(question: Question, user_choice_index: int) -> bool:
    """Return True if user_choice_index matches the question's correct answer."""
    return user_choice_index == question["correct_index"]


def format_question(question: Question, index: int) -> str:
    """Format a single question with options (a, b, c, d) for display."""
    lines = [f"Q{index + 1}. {question['question']}"]
    for i, opt in enumerate(question["options"]):
        if i < len(OPTION_LETTERS):
            lines.append(f"  {OPTION_LETTERS[i]}) {opt}")
    return "\n".join(lines)


def get_feedback(correct: bool, question: Question) -> str:
    """Return feedback message for the user after answering."""
    if correct:
        return "Correct! Well done."
    correct_letter = OPTION_LETTERS[question["correct_index"]]
    correct_text = question["options"][question["correct_index"]]
    return f"Wrong. The correct answer is {correct_letter}) {correct_text}"


def run(
    input_fn=None,
    print_fn=None,
) -> None:
    """
    Run the chatbot loop: show questions, read answers, give feedback.
    User can type 'exit', 'quit', or 'q' to stop.
    """
    input_fn = input_fn or input
    print_fn = print_fn or print
    questions = get_questions()

    print_fn("Welcome to the Python Quiz! Type 'exit', 'quit', or 'q' to leave.\n")

    while True:
        for i, q in enumerate(questions):
            print_fn(format_question(q, i))
            user_input = input_fn("Your answer: ").strip().lower()
            if user_input in EXIT_COMMANDS:
                print_fn("Goodbye!")
                return
            choice_idx = parse_choice(user_input, len(q["options"]))
            if choice_idx is None:
                print_fn("Invalid choice. Please enter a, b, c, or d (or exit to quit).\n")
                continue
            is_correct = check_answer(q, choice_idx)
            print_fn(get_feedback(is_correct, q))
            print_fn("")

        again = input_fn("Continue with another round? (y/n): ").strip().lower()
        if again in ("n", "no") or again in EXIT_COMMANDS:
            print_fn("Goodbye!")
            return
        print_fn("")


if __name__ == "__main__":
    run()
