"""User model schema."""

from typing import Optional
from pydantic import Field

from app.schemas.base import BaseSchema


class User(BaseSchema):
    """User Schema"""

    id: int = Field(...)
    name: str = Field(...)
    state: Optional[str] = Field(None)
    username: str = Field(...)
    email: Optional[str] = Field(None)
