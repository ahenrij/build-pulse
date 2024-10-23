"""User model schema."""

from typing import Optional
from pydantic import BaseModel, Field


class User(BaseModel):
    """User Schema"""

    id: int = Field(...)
    name: str = Field(...)
    state: Optional[str] = Field(None)
    username: str = Field(...)
    email: Optional[str] = Field(None)
