"""Commit Models."""

from pydantic import BaseModel, Field, AliasChoices

from app.schemas.base import string, date_time


class Commit(BaseModel):
    """Commit Schema"""

    id: int | str = Field(..., validation_alias=AliasChoices("id", "sha"))
    sha: string = Field(None)
    message: string
    title: string = Field(None, validation_alias="name")
    created_at: date_time = Field(
        None, validation_alias=AliasChoices("timestamp", "created_at")
    )
    url: string = Field(None, validation_alias=AliasChoices("url", "web_url"))
    author_name: string = Field(...)
    author_email: string = Field(...)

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
