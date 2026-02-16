# Python Quiz Chatbot — How to Use

This app is a small quiz that asks you Python questions and tells you if your answers are right or wrong. You can play as many rounds as you like and leave whenever you want.

---

## What You Need

- **Python** installed on your computer (version 3.10 or newer).
- If you're not sure, open a **Terminal** (Mac/Linux) or **Command Prompt** (Windows) and type:  
  `python3 --version`  
  If you see a version number, you're ready.

---

## How to Start the App

1. **Open a terminal**
   - **Mac:** Open "Terminal" (search for it in Spotlight or in Applications → Utilities).
   - **Windows:** Open "Command Prompt" or "PowerShell" (search in the Start menu).
   - **Linux:** Open "Terminal" from your applications.

2. **Go to the project folder**  
   Type the following (replace with the real path to your project if it's different):
   ```text
   cd /Users/vaceslav/IdeaProjects/hyperskill_ai_prjx/hyperskill_ai_chatbot
   ```
   Press **Enter**.

3. **Run the chatbot**  
   Type:
   ```text
   python3 chatbot.py
   ```
   Press **Enter**.

4. You should see a welcome message and the first question.

---

## How to Play

- Each question has **four choices**, labeled **a**, **b**, **c**, and **d**.
- Type **one letter** (a, b, c, or d) and press **Enter**.
- The app will tell you if you were **correct** or **wrong**, and show the right answer if you were wrong.
- After all questions, it will ask: **"Continue with another round? (y/n)"**
  - Type **y** and press **Enter** to play again.
  - Type **n** and press **Enter** to stop.

---

## How to Exit Anytime

You can leave the quiz without finishing the round:

- When you see **"Your answer:"**, type one of these and press **Enter**:
  - **exit**
  - **quit**
  - **q**

The app will say **"Goodbye!"** and close.

---

## Example Session

```text
Welcome to the Python Quiz! Type 'exit', 'quit', or 'q' to leave.

Q1. What keyword is used to define a function in Python?
  a) func
  b) def
  c) function
  d) define
Your answer: b
Correct! Well done.

...
Continue with another round? (y/n): n
Goodbye!
```

---

## REST API (for frontend)

The quiz is also exposed as a **REST API** using **FastAPI**. A web or mobile frontend can call these endpoints instead of using the terminal.

### Run the API server

From the project folder:

```text
pip install fastapi uvicorn
uvicorn api:app --reload
```

By default the API is at **http://127.0.0.1:8000**. Interactive docs: **http://127.0.0.1:8000/docs**.

### HTML / JS frontend

A plain frontend (HTML, CSS, and JavaScript only, no UI libraries) lives in the **`/frontend`** folder. To use it:

1. Start the API server (see above).
2. Open **`frontend/index.html`** in your browser (double-click or drag into the browser), or serve the `frontend` folder with any static file server.

The frontend calls the API at `http://127.0.0.1:8000` to load questions and submit answers. CORS is enabled on the API so the frontend can call it from another origin.

### Endpoints for frontend

| Method | Path | Description |
|--------|------|-------------|
| `GET` | `/` | Health check (status and service name). |
| `GET` | `/api/health` | Same as `/`; use for readiness probes. |
| `GET` | `/api/questions` | List all quiz questions (id, question text, options). Correct answer is not sent. |
| `GET` | `/api/questions/{question_id}` | Get one question by id (0-based). Returns 404 if id is out of range. |
| `POST` | `/api/questions/{question_id}/check` | Submit an answer; returns whether it is correct and a feedback message. |

### Request and response examples

**GET /api/questions**

Response (simplified):

```json
[
  {
    "id": 0,
    "question": "What keyword is used to define a function in Python?",
    "options": ["func", "def", "function", "define"]
  },
  ...
]
```

**GET /api/questions/0**

Response:

```json
{
  "id": 0,
  "question": "What keyword is used to define a function in Python?",
  "options": ["func", "def", "function", "define"]
}
```

**POST /api/questions/0/check**

Request body:

```json
{
  "choice": "b"
}
```

- `choice`: user’s answer — letter **a**, **b**, **c**, or **d** (case-insensitive), or number **1**–**4** (1 = first option).

Response:

```json
{
  "correct": true,
  "feedback": "Correct! Well done."
}
```

If the answer is wrong, `correct` is `false` and `feedback` includes the correct option (e.g. `"Wrong. The correct answer is b) def"`).

**Errors**

- `404`: `question_id` is negative or beyond the last question (for `GET /api/questions/{question_id}` or `POST .../check`).
- `400`: Invalid `choice` (e.g. not a, b, c, d or 1–4) on `POST .../check`.

To run the API tests: `python3 -m pytest tests/test_api.py -v` (requires `fastapi` and `httpx`).

---

## If Something Goes Wrong

- **"command not found: python3"**  
  Try `python` instead of `python3`, or install Python from [python.org](https://www.python.org/).

- **"No such file or directory"**  
  Make sure you used `cd` to open the folder where `chatbot.py` is located. You can check by typing `dir` (Windows) or `ls` (Mac/Linux) to see if `chatbot.py` is in the list.

- **Invalid choice**  
  If you type something other than a, b, c, or d (or exit/quit/q), the app will ask you to try again. Just type a valid letter or exit.

---

Enjoy the quiz!
