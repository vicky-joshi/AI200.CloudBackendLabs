from typing import Literal

from pydantic import BaseModel

from ai200_cloud_backend_labs.models import LearningRequestSubmittedMessage

SettlementDecision = Literal["complete", "abandon", "dead_letter", "defer"]


class ProcessingResult(BaseModel):
    decision: SettlementDecision
    reason: str


def process_learning_request_message(
    message: LearningRequestSubmittedMessage,
) -> ProcessingResult:
    if message.schema_version != 1:
        return ProcessingResult(
            decision="dead_letter",
            reason="Unsupported schema version.",
        )

    if message.topic == "timeout":
        return ProcessingResult(
            decision="abandon",
            reason="Temporary dependency timeout.",
        )

    if message.topic == "missing-profile":
        return ProcessingResult(
            decision="defer",
            reason="Dependent learner profile is not ready yet.",
        )

    return ProcessingResult(
        decision="complete",
        reason="Learning request processed successfully.",
    )
