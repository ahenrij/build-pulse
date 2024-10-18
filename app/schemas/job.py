"""Job models."""

from datetime import datetime
from typing import Annotated, Optional
from dateutil import parser
from pydantic import BaseModel, Field, AliasChoices, AliasPath, BeforeValidator

from .user import User
from .commit import Commit
from .runner import Runner


def parse_datetime(value: str):
    """Parse string datetime"""
    if not isinstance(value, str):
        return value
    if value.strip():
        try:
            return parser.isoparse(value[:-4] if value.endswith(" UTC") else value)
        except Exception as e:
            raise ValueError(str(e))  # noqa
    else:
        return None


date_time = Annotated[datetime | None, BeforeValidator(parse_datetime)]


class JobBase(BaseModel):
    """Job Schema"""

    class Settings:
        """Job Document Settings"""

        use_state_management = True

    id: int = Field(
        ...,
        serialization_alias="_id",
        validation_alias=AliasChoices("id", "_id", "build_id"),
    )
    stage: str = Field(..., validation_alias="build_stage")
    name: str = Field(..., validation_alias="build_name")
    status: str = Field(..., validation_alias="build_status")
    branch: str = Field(validation_alias="ref")
    created_at: date_time = Field(..., validation_alias="build_created_at")
    started_at: Optional[date_time] = Field(None, validation_alias="build_started_at")
    finished_at: Optional[date_time] = Field(None, validation_alias="build_finished_at")
    duration: Optional[float] = Field(None, validation_alias="build_duration")
    queued_duration: Optional[float] = Field(
        None, validation_alias="build_queued_duration"
    )
    failure_reason: Optional[str] = Field(
        None, coerce_numbers_to_str=True, validation_alias="build_failure_reason"
    )
    allow_failure: bool = Field(..., validation_alias="build_allow_failure")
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
