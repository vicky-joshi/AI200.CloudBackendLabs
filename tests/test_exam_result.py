from fastapi.testclient import TestClient

from ai200_cloud_backend_labs.main import app

client = TestClient(app)


def test_get_exam_result_returns_exam_result() -> None:
    response = client.get("/exam-result")
    assert response.status_code == 200
    assert response.json() == {"student": "Alice", "score": 85, "passed": False}


def test_post_exam_result_returns_created_result() -> None:
    request_body = {"student": "Bob", "score": 90, "passed": True}
    response = client.post("/exam-result", json=request_body)
    assert response.status_code == 200
    assert response.json() == request_body


def test_post_exam_result_rejects_invalid_score() -> None:
    request_body = {"student": "Charlie", "score": 150, "passed": True}
    response = client.post("/exam-result", json=request_body)
    assert response.status_code == 422
