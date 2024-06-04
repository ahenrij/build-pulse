"""Job models."""

from datetime import datetime
from typing import Optional
from beanie import Document
from pydantic import Field, AliasChoices

from .user import User
from .commit import Commit
from .runner import Runner


class Job(Document):
    """Job Schema"""

    id: int = Field(..., alias="_id")
    stage: str = Field(..., alias="build_id")
    name: str = Field(..., alias="build_name")
    status: str = Field(..., alias="build_status")
    branch: str = Field(alias="ref")
    created_at: datetime = Field(..., alias="build_created_at")
    started_at: Optional[datetime] = Field(None, alias="build_started_at")
    finished_at: Optional[str] = Field(None, alias="build_finished_at")
    duration: Optional[int] = Field(None, alias="build_duration")
    queued_duration: Optional[int] = Field(None, alias="build_queued_duration")
    failure_reason: Optional[str] = Field(None, alias="build_failure_reason")
    allow_failure: bool = Field(...)
    logs: Optional[str] = Field(None)
    user: User = Field(...)
    commit: Optional[Commit] = Field(None)
    runner: Optional[Runner] = Field(None)
    environment: Optional[str] = Field(None, alias="environment.name")
    pipeline_id: int = Field(
        ..., validation_alias=AliasChoices("pipeline.id", "pipeline_id")
    )
    project_id: int = Field(
        ...,
        validation_alias=AliasChoices(
            "pipeline.project_id", "project_id", "project.id"
        ),
    )
