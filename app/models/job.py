from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class Job(BaseModel):
    id: int
    stage: str
    name: str
    status: str
    created_at: datetime
    started_at: Optional[datetime]
    finished_at: Optional[str] = None
    duration: Optional[int] = None
    queued_duration: Optional[int] = None
    failure_reason: Optional[str] = None
    allow_failure: bool
    logs: Optional[str] = None
    pipeline_id: Optional[str] = None
    project_id: Optional[str] = None
