"""
REST API for the Python quiz chatbot.
Exposes endpoints for frontend: list questions, get one question, submit answer and get feedback.
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from chatbot import (
    get_questions,
    parse_choice,
    check_answer,
    get_feedback,
)
from pydantic import BaseModel, Field

app = FastAPI(
    title="Python Quiz Chatbot API",
    description="REST API for the Python quiz. Use it to build a web or mobile frontend.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# --- Response/request models (no correct answer exposed to client) ---


class QuestionOut(BaseModel):
    """Question as returned to the client (correct answer not included)."""

    id: int = Field(..., description="Question index (0-based).")
    question: str = Field(..., description="Question text.")
    options: list[str] = Field(..., description="Answer options; choice by letter a, b, c, d.")


class CheckAnswerRequest(BaseModel):
    """Body for submitting an answer."""

    choice: str = Field(..., description="User choice: letter a, b, c, or d (case-insensitive).")


class CheckAnswerResponse(BaseModel):
    """Response after checking an answer."""

    correct: bool = Field(..., description="True if the chosen option is correct.")
    feedback: str = Field(..., description="Message to show the user (e.g. 'Correct! Well done.').")


class HealthResponse(BaseModel):
    """Health check response."""

    status: str = "ok"
    service: str = "python-quiz-api"


# --- Endpoints ---


@app.get("/", response_model=HealthResponse)
def root() -> HealthResponse:
    """Root path: health check for load balancers and frontend."""
    return HealthResponse()


@app.get("/api/health", response_model=HealthResponse)
def health() -> HealthResponse:
    """Explicit health check endpoint."""
    return HealthResponse()


@app.get("/api/questions", response_model=list[QuestionOut])
def list_questions() -> list[QuestionOut]:
    """
    Return all quiz questions.
    Use this to render the quiz: show question text and options. Correct answer is not included.
    """
    questions = get_questions()
    return [
        QuestionOut(id=i, question=q["question"], options=q["options"])
        for i, q in enumerate(questions)
    ]


@app.get("/api/questions/{question_id}", response_model=QuestionOut)
def get_question(question_id: int) -> QuestionOut:
    """
    Return a single question by id (0-based index).
    Raises 404 if question_id is out of range.
    """
    questions = get_questions()
    if question_id < 0 or question_id >= len(questions):
        raise HTTPException(status_code=404, detail="Question not found")
    q = questions[question_id]
    return QuestionOut(id=question_id, question=q["question"], options=q["options"])


@app.post(
    "/api/questions/{question_id}/check",
    response_model=CheckAnswerResponse,
)
def check_question_answer(question_id: int, body: CheckAnswerRequest) -> CheckAnswerResponse:
    """
    Check the user's answer for the given question.
    Accepts choice as a letter (a, b, c, d) or 1-based number (1-4).
    Returns whether the answer is correct and a feedback message.
    """
    questions = get_questions()
    if question_id < 0 or question_id >= len(questions):
        raise HTTPException(status_code=404, detail="Question not found")
    q = questions[question_id]
    choice_idx = parse_choice(body.choice.strip(), len(q["options"]))
    if choice_idx is None:
        raise HTTPException(
            status_code=400,
            detail="Invalid choice. Use a, b, c, or d (or 1-4).",
        )
    correct = check_answer(q, choice_idx)
    feedback = get_feedback(correct, q)
    return CheckAnswerResponse(correct=correct, feedback=feedback)
