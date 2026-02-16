"""
Test cases for the FastAPI REST API (chatbot endpoints).

Behavior under test:
- Analyze the chatbot script and expose it via REST using FastAPI.
- All endpoints are for future frontend calls: health, list questions, get question, check answer.
"""

import pytest
from fastapi.testclient import TestClient

from api import app
from chatbot import get_questions

client = TestClient(app)


# --- Health ---


def test_root_returns_ok():
    """GET / returns health status for load balancers and frontend."""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"
    assert "service" in data


def test_health_endpoint_returns_ok():
    """GET /api/health returns health status."""
    response = client.get("/api/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"
    assert data["service"] == "python-quiz-api"


# --- List questions ---


def test_list_questions_returns_all_questions():
    """GET /api/questions returns all quiz questions for frontend to render."""
    response = client.get("/api/questions")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    expected_count = len(get_questions())
    assert len(data) == expected_count
    assert expected_count >= 4
    assert expected_count <= 5


def test_list_questions_each_item_has_id_question_options():
    """Each item from GET /api/questions has id, question, and options; no correct answer."""
    response = client.get("/api/questions")
    assert response.status_code == 200
    for item in response.json():
        assert "id" in item
        assert "question" in item
        assert "options" in item
        assert "correct_index" not in item
        assert isinstance(item["options"], list)
        assert len(item["options"]) >= 1


def test_list_questions_ids_are_zero_based_consecutive():
    """Question ids are 0-based and consecutive."""
    response = client.get("/api/questions")
    assert response.status_code == 200
    data = response.json()
    for i, item in enumerate(data):
        assert item["id"] == i


# --- Get single question ---


def test_get_question_by_id_returns_question():
    """GET /api/questions/{id} returns the question when id is valid."""
    response = client.get("/api/questions/0")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 0
    assert "question" in data
    assert "options" in data
    assert "correct_index" not in data


def test_get_question_out_of_range_returns_404():
    """GET /api/questions/{id} returns 404 when id is out of range."""
    n = len(get_questions())
    response_negative = client.get(f"/api/questions/-1")
    response_too_high = client.get(f"/api/questions/{n}")
    assert response_negative.status_code == 404
    assert response_too_high.status_code == 404


# --- Check answer ---


def test_check_answer_correct_returns_correct_true_and_positive_feedback():
    """POST /api/questions/{id}/check with correct choice returns correct=true and positive feedback."""
    # First question has correct_index 1 => "b" is correct
    response = client.post(
        "/api/questions/0/check",
        json={"choice": "b"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["correct"] is True
    assert "correct" in data["feedback"].lower() or "well done" in data["feedback"].lower()


def test_check_answer_incorrect_returns_correct_false_and_feedback_with_right_answer():
    """POST /api/questions/{id}/check with wrong choice returns correct=false and feedback with correct option."""
    response = client.post(
        "/api/questions/0/check",
        json={"choice": "a"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["correct"] is False
    assert "wrong" in data["feedback"].lower() or "correct" in data["feedback"].lower()


def test_check_answer_accepts_letter_case_insensitive():
    """POST /api/questions/{id}/check accepts uppercase and lowercase letters."""
    response = client.post(
        "/api/questions/0/check",
        json={"choice": "B"},
    )
    assert response.status_code == 200
    assert response.json()["correct"] is True


def test_check_answer_accepts_one_based_number():
    """POST /api/questions/{id}/check accepts numeric choice 1-4 (1 = first option)."""
    # First question: correct is index 1 = second option = "2"
    response = client.post(
        "/api/questions/0/check",
        json={"choice": "2"},
    )
    assert response.status_code == 200
    assert response.json()["correct"] is True


def test_check_answer_invalid_choice_returns_400():
    """POST /api/questions/{id}/check with invalid choice returns 400 and error detail."""
    response = client.post(
        "/api/questions/0/check",
        json={"choice": "z"},
    )
    assert response.status_code == 400
    data = response.json()
    assert "detail" in data


def test_check_answer_question_not_found_returns_404():
    """POST /api/questions/{id}/check with out-of-range id returns 404."""
    n = len(get_questions())
    response = client.post(
        f"/api/questions/{n}/check",
        json={"choice": "a"},
    )
    assert response.status_code == 404


def test_check_answer_all_questions_have_check_behavior():
    """Each question id from GET /api/questions can be used with POST .../check."""
    list_resp = client.get("/api/questions")
    assert list_resp.status_code == 200
    questions = list_resp.json()
    for q in questions:
        qid = q["id"]
        # Submit first option for each; we only verify endpoint succeeds (200 or 400 for invalid)
        resp = client.post(
            f"/api/questions/{qid}/check",
            json={"choice": "a"},
        )
        assert resp.status_code in (200, 400), f"question id {qid} should return 200 or 400"
