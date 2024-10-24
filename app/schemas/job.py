"""Job models."""

from typing import Optional

from pydantic import (
    Field,
    AliasChoices,
    AliasPath,
)

from app.schemas.base import BaseSchema, date_time

from .user import User
from .commit import Commit
from .runner import Runner


class JobBase(BaseSchema):
    """Job Schema"""

    class Settings:
        """Job Document Settings"""

        use_state_management = True

    id: int = Field(
        ...,
        validation_alias=AliasChoices("id", "_id", "build_id"),
    )
    stage: str = Field(..., alias=AliasChoices("build_stage", "stage"))
    name: str = Field(..., validation_alias=AliasChoices("build_name", "name"))
    status: str = Field(..., validation_alias=AliasChoices("build_status", "status"))
    branch: str = Field(validation_alias="ref")
    created_at: date_time = Field(
        ..., validation_alias=AliasChoices("build_created_at", "created_at")
    )
    started_at: Optional[date_time] = Field(
        None, validation_alias=AliasChoices("build_started_at", "started_at")
    )
    finished_at: Optional[date_time] = Field(
        None, validation_alias=AliasChoices("build_finished_at", "finished_at")
    )
    duration: Optional[float] = Field(
        None, validation_alias=AliasChoices("build_duration", "duration")
    )
    queued_duration: Optional[float] = Field(
        None, validation_alias=AliasChoices("build_queued_duration", "queued_duration")
    )
    failure_reason: Optional[str] = Field(
        None,
        coerce_numbers_to_str=True,
        validation_alias=AliasChoices("build_failure_reason", "failure_reason"),
    )
    allow_failure: bool = Field(
        ..., validation_alias=AliasChoices("build_allow_failure", "allow_failure")
    )
    logs: Optional[str] = Field(None)
    user: Optional[User] = Field(None)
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


class JobCreate(JobBase):
    """Job Create Schema."""


class JobUpdate(JobBase):
    """Job Creation Schema."""


class JobInDB(JobBase):
    """Job in Database."""

    class Config:
        """Config."""

        from_attributes = True


# Properties to return to client
class Job(JobInDB):
    """Job Schema."""
