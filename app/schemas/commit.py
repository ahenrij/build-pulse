"""Commit Models."""

from typing import Optional
from pydantic import Field, AliasChoices

from app.schemas.base import BaseSchema


class Commit(BaseSchema):
    """Commit Schema"""

    id: int | str = Field(..., validation_alias=AliasChoices("id", "sha"))
    sha: Optional[str] = Field(None)
    message: Optional[str]
    title: Optional[str] = Field(None, validation_alias="name")
    created_at: Optional[str] = Field(
        None, validation_alias=AliasChoices("timestamp", "created_at")
    )
    url: Optional[str] = Field(None, validation_alias=AliasChoices("url", "web_url"))
    author_name: str = Field(...)
    author_email: str = Field(...)

    class Config:
        """Commit Config."""

        json_schema_extra = {
            "commit": {
                "id": "0ff3ae198f8601a285adcf5c0fff204ee6fba5fd",
                "message": "Test the CI integration.",
                "short_id": "0ff3ae19",
                "title": "Test the CI integration.",
                "created_at": "2015-12-24T16:51:14.000+01:00",
                "author_email": "admin@example.com",
                "author_name": "Administrator",
            }
        }
