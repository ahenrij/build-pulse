"""User model schema."""

from pydantic import BaseModel, EmailStr, Field


class User(BaseModel):
    """User Schema"""

    id: int = Field(...)
    name: str = Field(...)
    username: str = Field(...)
    email: EmailStr = Field(...)
