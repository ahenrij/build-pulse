"""Ai model Models."""

from pydantic import BaseModel, Field, ConfigDict
from app.enums.model_type_enum import ModelTypeEnum
from app.schemas.base import string


class AIModelBase(BaseModel):
    """AIModel Schema"""

    project_id: int = Field(...)
    version: string = Field(pattern=r"^\d+\.\d+\.\d+$")
    description: string = None
    model_type: ModelTypeEnum = Field(...)


class AIModelCreate(AIModelBase):
    """AIModel Create Schema."""


class AIModelUpdate(AIModelBase):
    """AIModel Update Schema."""


class AIModelInDB(AIModelBase):
    """AIModel in Database."""

    model_config = ConfigDict(from_attributes=True)


class AIModel(AIModelInDB):
    """AIModel Schema."""
