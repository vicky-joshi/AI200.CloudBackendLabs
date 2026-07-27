from datetime import datetime, timezone
from uuid import uuid4

from pydantic import BaseModel, ConfigDict, Field


class ExamResult(BaseModel):
    student: str
    score: int
    passed: bool


class LearningRequest(BaseModel):
    student: str
    topic: str
    goal: str
    priority: str


class LearningRequestResponse(BaseModel):
    request_id: str
    status: str
    message: str
    request: LearningRequest


class LearningRequestSubmittedMessage(BaseModel):
    message_type: str = "LearningRequestSubmitted"
    schema_version: int = 1
    request_id: str
    correlation_id: str
    student: str
    topic: str
    goal: str
    priority: str
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


class RuntimeConfigurationResponse(BaseModel):
    label: str
    daily_minutes: int
    recommendations_enabled: bool


class LearningRequestDocument(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    id: str = Field(default_factory=lambda: str(uuid4()))
    student_id: str = Field(alias="studentId")
    student: str
    topic: str
    goal: str
    priority: str
    status: str = "pending"
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        alias="createdAt",
    )
