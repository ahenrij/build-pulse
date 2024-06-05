"""Job models."""

from datetime import datetime
from typing import Optional
from beanie import Document
from pydantic import Field, AliasChoices, AliasPath

from .user import User
from .commit import Commit
from .runner import Runner


class Job(Document):
    """Job Schema"""

    class Settings:
        """Job Document Settings"""

        use_state_management = True

    id: int = Field(..., alias="_id")
    stage: str = Field(..., validation_alias="build_id")
    name: str = Field(..., validation_alias="build_name")
    status: str = Field(..., validation_alias="build_status")
    branch: str = Field(validation_alias="ref")
    created_at: datetime = Field(..., validation_alias="build_created_at")
    started_at: Optional[datetime] = Field(None, validation_alias="build_started_at")
    finished_at: Optional[str] = Field(None, validation_alias="build_finished_at")
    duration: Optional[float] = Field(None, validation_alias="build_duration")
    queued_duration: Optional[float] = Field(
        None, validation_alias="build_queued_duration"
    )
    failure_reason: Optional[str] = Field(
        None, coerce_numbers_to_str=True, validation_alias="build_failure_reason"
    )
    allow_failure: bool = Field(...)
    logs: Optional[str] = Field(None)
    user: User = Field(...)
    commit: Optional[Commit] = Field(None)
    runner: Optional[Runner] = Field(None)
    environment: Optional[str] = Field(None, validation_alias="environment.name")
    pipeline_id: int = Field(
        ..., validation_alias=AliasChoices(AliasPath("pipeline", "id"), "pipeline_id")
    )
    project_id: int = Field(
        ...,
        validation_alias=AliasChoices(
            AliasPath("pipeline", "project_id"),
            "project_id",
            AliasPath("project", "id"),
        ),
    )
