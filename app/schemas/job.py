"""Job models."""

from typing import Optional

from pydantic import (
    BaseModel,
    Field,
    AliasChoices,
    AliasPath,
)

from app.schemas.base import string, date_time

from .user import User
from .commit import Commit
from .runner import Runner
from enums import FlakyHatEnum


class JobBase(BaseModel):
    """Job Schema"""

    class Settings:
        """Job Document Settings"""

        use_state_management = True

    id: int = Field(
        ...,
        validation_alias=AliasChoices("id", "_id", "build_id"),
    )
    stage: string = Field(..., alias=AliasChoices("build_stage", "stage"))
    name: string = Field(..., validation_alias=AliasChoices("build_name", "name"))
    status: string = Field(..., validation_alias=AliasChoices("build_status", "status"))
    branch: string = Field(validation_alias=AliasChoices("ref", "branch"))
    created_at: date_time = Field(
        ..., validation_alias=AliasChoices("build_created_at", "created_at")
    )
    started_at: date_time = Field(
        None, validation_alias=AliasChoices("build_started_at", "started_at")
    )
    finished_at: date_time = Field(
        None, validation_alias=AliasChoices("build_finished_at", "finished_at")
    )
    duration: Optional[float] = Field(
        None, validation_alias=AliasChoices("build_duration", "duration")
    )
    queued_duration: Optional[float] = Field(
        None, validation_alias=AliasChoices("build_queued_duration", "queued_duration")
    )
    failure_reason: string = Field(
        None,
        coerce_numbers_to_str=True,
        validation_alias=AliasChoices("build_failure_reason", "failure_reason"),
    )
    allow_failure: bool = Field(
        ..., validation_alias=AliasChoices("build_allow_failure", "allow_failure")
    )
    logs: string = Field(None)
    user: Optional[User] = Field(None)
    commit: Optional[Commit] = Field(None)
    runner: Optional[Runner] = Field(None)
    environment: string = Field(
        None, validation_alias=AliasChoices("environment.name", "environment")
    )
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


class JobUpdate(BaseModel):
    """Job Creation Schema."""

    flaky_hat: Optional[FlakyHatEnum] = None


class JobInDB(JobBase):
    """Job in Database."""

    class Config:
        """Config."""

        from_attributes = True


# Properties to return to client
class Job(JobInDB):
    """Job Schema."""
