"""Projects Models."""
from pydantic import BaseModel, Field


class Project(BaseModel):
    """Project Schema"""

    id: int = Field(...)
    name: str = Field(...)
    url: str = Field(..., validation_alias="web_url")
    namespace: str = Field()
    default_branch: str = Field(...)
