from datetime import datetime, timezone

from pydantic import BaseModel, Field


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