"""Projects Models."""

from pydantic import BaseModel, Field

from app.schemas.base import string, date_time


class ProjectBase(BaseModel):
    """Project Schema"""

    id: int = Field(...)
    name: string = Field(...)
    description: string = Field(None)
    default_branch: string = Field(...)
    languages: dict = Field(None)
    star_count: int = Field(...)
    forks_count: int = Field(...)
    created_at: date_time = Field(...)
    last_activity_at: date_time = Field(...)


class ProjectCreate(ProjectBase):
    """Project Create Schema."""


class ProjectUpdate(ProjectBase):
    """Project Creation Schema."""


class ProjectInDB(ProjectBase):
    """Project in Database."""

    class Config:
        """Config."""

        from_attributes = True


# Properties to return to client
class Project(ProjectInDB):
    """Project Schema."""
