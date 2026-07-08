from ai200_cloud_backend_labs.models import LearningRequestSubmittedMessage


def test_learning_request_message_can_be_loaded_from_json() -> None:
    message_json = """
    {
      "message_type": "LearningRequestSubmitted",
      "schema_version": 1,
      "request_id": "request-1",
      "correlation_id": "correlation-1",
      "student": "Bob",
      "topic": "Service Bus",
      "goal": "Prepare for AI-200",
      "priority": "high",
      "created_at": "2026-06-15T10:00:00Z"
    }
    """
    message = LearningRequestSubmittedMessage.model_validate_json(message_json)
    assert message.request_id == "request-1"
    assert message.correlation_id == "correlation-1"
    assert message.topic == "Service Bus"
    assert message.schema_version == 1
