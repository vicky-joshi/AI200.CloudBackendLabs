from fastapi.testclient import TestClient

from ai200_cloud_backend_labs.main import app

client = TestClient(app)


def test_post_learning_request_returns_accepted_response() -> None:
    request_body = {
        "student": "Bob",
        "topic": "Service Bus",
        "goal": "Prepare for AI-200",
        "priority": "high",
    }

    response = client.post("/learning-requests", json=request_body)

    assert response.status_code == 202
    response_body = response.json()
    assert response_body["request_id"]
    assert response_body["status"] == "accepted"
    assert response_body["request"] == request_body


def test_post_learning_request_rejects_missing_topic() -> None:
    request_body = {
        "student": "Bob",
        "goal": "Prepare for AI-200",
        "priority": "high",
    }

    response = client.post("/learning-requests", json=request_body)

    assert response.status_code == 422
