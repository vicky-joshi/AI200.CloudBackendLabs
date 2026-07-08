from ai200_cloud_backend_labs import message_builder
from ai200_cloud_backend_labs.models import LearningRequest


def test_build_learning_request_submitted_message() -> None:
    request = LearningRequest(
        student="Bob",
        topic="Service Bus",
        goal="Prepare for AI-200",
        priority="high",
    )

    message = message_builder.build_learning_request_submitted_message(request)

    assert message.message_type == "LearningRequestSubmitted"
    assert message.schema_version == 1
    assert message.request_id
    assert message.correlation_id
    assert message.student == "Bob"
    assert message.topic == "Service Bus"
    assert message.goal == "Prepare for AI-200"
    assert message.priority == "high"
    assert message.created_at is not None
