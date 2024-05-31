from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field

from .user import User


class Job(BaseModel):
    """Job Schema"""

    id: int = Field(...)
    stage: str = Field(...)
    name: str = Field(...)
    status: str = Field(...)
    created_at: datetime = Field(...)
    started_at: Optional[datetime] = Field(None)
    finished_at: Optional[str] = Field(None)
    duration: Optional[int] = Field(None)
    queued_duration: Optional[int] = Field(None)
    failure_reason: Optional[str] = Field(None)
    allow_failure: bool = Field(...)
    logs: Optional[str] = Field(None)
    user: User = Field(...)
    environment: Optional[str] = Field(None, alias="environment.name")
