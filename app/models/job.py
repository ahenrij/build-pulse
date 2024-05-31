from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, AliasChoices

from .user import User
from .commit import Commit
from .runner import Runner


class Job(BaseModel):
    """Job Schema"""

    id: int = Field(...)
    stage: str = Field(...)
    name: str = Field(...)
    status: str = Field(...)
    branch: str = Field(alias="ref")
    created_at: datetime = Field(...)
    started_at: Optional[datetime] = Field(None)
    finished_at: Optional[str] = Field(None)
    duration: Optional[int] = Field(None)
    queued_duration: Optional[int] = Field(None)
    failure_reason: Optional[str] = Field(None)
    allow_failure: bool = Field(...)
    logs: Optional[str] = Field(None)
    user: User = Field(...)
    commit: Optional[Commit] = Field(None)
    runner: Optional[Runner] = Field(None)
    environment: Optional[str] = Field(None, alias="environment.name")
    pipelineId: int = Field(
        ..., validation_alias=AliasChoices("pipeline.id", "pipeline_id")
    )
    projectId: int = Field(
        ...,
        validation_alias=AliasChoices(
            "pipeline.project_id", "project_id", "project.id"
        ),
    )
