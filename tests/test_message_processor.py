from ai200_cloud_backend_labs.message_processor import process_learning_request_message
from ai200_cloud_backend_labs.models import LearningRequestSubmittedMessage


def create_message(
    topic: str = "Service Bus",
    schema_version: int = 1,
) -> LearningRequestSubmittedMessage:
    return LearningRequestSubmittedMessage(
        schema_version=schema_version,
        request_id="request-1",
        correlation_id="correlation-1",
        student="Bob",
        topic=topic,
        goal="Prepare for AI-200",
        priority="high",
    )


def test_process_valid_message_completes() -> None:
    message = create_message()

    result = process_learning_request_message(message)

    assert result.decision == "complete"


def test_process_timeout_message_abandons() -> None:
    message = create_message(topic="timeout")

    result = process_learning_request_message(message)

    assert result.decision == "abandon"


def test_process_unsupported_schema_dead_letters() -> None:
    message = create_message(schema_version=99)

    result = process_learning_request_message(message)

    assert result.decision == "dead_letter"


def test_process_missing_profile_defers() -> None:
    message = create_message(topic="missing-profile")

    result = process_learning_request_message(message)

    assert result.decision == "defer"
