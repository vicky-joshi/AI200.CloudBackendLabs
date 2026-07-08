from uuid import uuid4

from ai200_cloud_backend_labs.models import (
    LearningRequest,
    LearningRequestSubmittedMessage,
)


def build_learning_request_submitted_message(
    request: LearningRequest,
) -> LearningRequestSubmittedMessage:
    request_id = str(uuid4())
    correlation_id = str(uuid4())
    return LearningRequestSubmittedMessage(
        request_id=request_id,
        correlation_id=correlation_id,
        student=request.student,
        topic=request.topic,
        goal=request.goal,
        priority=request.priority,
    )
