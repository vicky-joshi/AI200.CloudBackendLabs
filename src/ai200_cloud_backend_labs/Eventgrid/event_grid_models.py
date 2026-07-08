from datetime import datetime, timezone
from uuid import uuid4

from pydantic import BaseModel, Field


class LearningContentPublishedData(BaseModel):
    content_id: str
    title: str
    level: str
    tags: list[str]


class EventGridEvent(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid4()))
    eventType: str
    subject: str
    eventTime: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    data: LearningContentPublishedData
    dataVersion: str = "1.0"
