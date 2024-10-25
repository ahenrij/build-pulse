"""User model schema."""

from pydantic import BaseModel, Field

from app.schemas.base import string


class User(BaseModel):
    """User Schema"""

    id: int = Field(...)
    name: string = Field(...)
    state: string = Field(None)
    username: string = Field(...)
    email: string = Field(None)
