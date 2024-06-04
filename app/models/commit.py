"""Commit Models."""

from typing import Optional
from pydantic import BaseModel, Field


class Commit(BaseModel):
    """Commit Schema"""

    id: str = Field(..., alias="sha")
    message: Optional[str]
    title: Optional[str] = Field(None, alias="name")
    created_at: str = Field(..., alias="timestamp")
    url: str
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
