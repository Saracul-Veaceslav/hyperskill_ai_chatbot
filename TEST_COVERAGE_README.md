# Test Coverage — Simple Explanation

This document explains what "tests" and "test coverage" mean for this project, in plain language.

---

## What Are Tests?

Tests are **small automatic checks** that make sure the app does what it’s supposed to do.

Instead of you clicking and typing every time to see if the quiz works, the computer runs these checks in a few seconds. If something is broken, one or more tests will **fail** (turn red or show an error). If everything is fine, all tests **pass** (usually shown in green or "passed").

Think of tests as a **safety net**: when you or someone else changes the code later, running the tests helps catch mistakes before users see them.

---

## What Is Test Coverage?

**Test coverage** answers the question: **"How much of our code did the tests actually run?"**

- **High coverage** means most of the code (e.g. 80–100%) was executed during the tests. We have more confidence that those parts work.
- **Low coverage** means a lot of code was never run by any test. Those parts might still have bugs we haven’t checked.

Coverage is usually given as a **percentage** (e.g. 85%). It does **not** tell you that the app is correct in every situation; it only tells you how much of the code was "touched" by the tests.

---

## What Do We Test in This Project?

The tests for the Python Quiz Chatbot check things like:

| What we check | Why it matters |
|---------------|----------------|
| There are 4–5 questions | The app is supposed to have a small set of questions. |
| Each question has choices and a correct answer | So the quiz can show options and know the right answer. |
| Questions are about Python | The quiz is a Python quiz. |
| Your answer is checked correctly | Right answers are marked right, wrong ones wrong. |
| You can type **a**, **b**, **c**, **d** (or 1–4) | The app accepts the answers we expect. |
| Typing **exit**, **quit**, or **q** lets you leave | You can exit whenever you want. |
| Wrong answers get feedback with the correct option | You learn from mistakes. |
| You can play multiple rounds and then stop | The app keeps running until you choose to quit. |

So: the tests make sure the quiz **behaves** the way we designed it (questions, choices, checking, feedback, exit, multiple rounds).

---

## How to Run the Tests (No Tech Background Needed)

You run the tests from the same place you run the app: the **terminal** (or command line).

1. **Open the terminal** and **go to the project folder** (same as in the main README):
   ```text
   cd /Users/vaceslav/IdeaProjects/hyperskill_ai_prjx/hyperskill_ai_chatbot
   ```

2. **Run all tests:**
   ```text
   python3 -m pytest tests/test_chatbot.py -v
   ```
   - **pytest** is the program that runs the tests.
   - **tests/test_chatbot.py** is the file where the tests live.
   - **-v** means "verbose": you see the name of each test and whether it passed or failed.

3. **What you’ll see:**
   - A list of test names with **PASSED** or **FAILED**.
   - At the end, something like **"19 passed"** (if everything is OK) or how many failed.

You don’t need to understand the code inside the test file; you only need to know: **all tests should pass** after any change to the app.

---

## How to Run Tests *With* Coverage

This step is **optional**. It shows the coverage percentage and which lines were run.

1. **Install the coverage tool** (one time):
   ```text
   python3 -m pip install pytest-cov
   ```

2. **Run tests with coverage:**
   ```text
   python3 -m pytest tests/test_chatbot.py -v --cov=chatbot --cov-report=term-missing
   ```

3. **What you’ll see:**
   - The same test results as before.
   - A **coverage report** for the `chatbot` code:
     - **Percentage** of lines covered (e.g. 85%).
     - Optionally, which **lines** were not run (if you use `term-missing`).

A higher percentage means more of the chatbot code was executed during the tests. We aim for high coverage so that most of the app is checked automatically.

---

## Short Summary

- **Tests** = automatic checks that the quiz works as intended.
- **Test coverage** = how much of the code those tests actually run (as a percentage).
- **Run tests:**  
  `python3 -m pytest tests/test_chatbot.py -v`
- **Run tests with coverage (optional):**  
  Install `pytest-cov`, then:  
  `python3 -m pytest tests/test_chatbot.py -v --cov=chatbot --cov-report=term-missing`

If all tests pass and coverage is high, the app is in good shape for further use or changes.
