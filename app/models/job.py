from typing import Optional

from pydantic import BaseModel


class Job(BaseModel):
    id: int
    stage: str
    name: str
    status: str
    created_at: str
    finished_at: Optional[str] = None
    duration: Optional[int] = None
    queued_duration: Optional[int] = None
    failure_reason: Optional[str] = None
    logs: Optional[str] = None