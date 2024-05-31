"""User model schema."""

from pydantic import BaseModel, EmailStr, Field


class User(BaseModel):
    """User Schema"""

    id: int = Field(...)
    name: str = Field(...)
    state: str = Field(None)
    username: str = Field(None)
    email: EmailStr = Field(...)
