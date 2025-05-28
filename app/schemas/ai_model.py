"""Ai model Models."""

from pydantic import BaseModel, Field

from app.schemas.base import string


class AIModelBase(BaseModel):
    """AIModel Schema"""

    id: int = Field(...)
    project_id: int = Field(...)
    version: string = Field(...)
    model: bytes = Field(...)

   

class AIModelCreate(AIModelBase):
    """AIModel Create Schema."""


class AIModelUpdate(AIModelBase):
    """AIModel Update Schema."""


class AIModelInDB(AIModelBase):
    """AIModel in Database."""

    class Config:
        """Config."""

        from_attributes = True


class AIModel(AIModelInDB):
    """AIModel Schema."""
