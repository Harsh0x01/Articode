from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def test_submit_feedback():
    response = client.post(
        "/feedback",
        json={"issue_id": "test-123", "rating": 4, "comment": "Good suggestion"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["message"] == "Feedback recorded"
    assert data["id"] > 0


def test_feedback_minimal():
    response = client.post(
        "/feedback",
        json={"issue_id": "test-456", "rating": 5},
    )
    assert response.status_code == 200


def test_feedback_invalid_rating():
    response = client.post(
        "/feedback",
        json={"issue_id": "test-789", "rating": 0},
    )
    assert response.status_code == 422


def test_feedback_invalid_rating_high():
    response = client.post(
        "/feedback",
        json={"issue_id": "test-789", "rating": 6},
    )
    assert response.status_code == 422


def test_feedback_stats():
    r = client.get("/feedback/stats")
    assert r.status_code == 200
    data = r.json()
    assert "total" in data
    assert "avg_rating" in data
