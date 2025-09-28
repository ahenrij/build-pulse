"""Pipeline schemas."""

from pydantic import BaseModel, ConfigDict, Field

from app.schemas.base import string


class PipelineBase(BaseModel):
    """Pipeline Schema."""

    id: int = Field(...)
    config: string = Field(...)
    project_id: int = Field(...)


class PipelineCreate(PipelineBase):
    """Pipeline Create Schema."""


class PipelineUpdate(PipelineBase):
    """Pipeline Creation Schema."""


class PipelineInDB(PipelineBase):
    """Pipeline in Database."""

    model_config = ConfigDict(from_attributes=True)


# Properties to return to client
class Pipeline(PipelineInDB):
    """Pipeline Schema."""
