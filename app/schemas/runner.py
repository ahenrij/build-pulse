"""Runner models."""

from typing import Optional
from pydantic import BaseModel, Field

from app.schemas.base import string


class Runner(BaseModel):
    """Runner Schema"""

    id: int
    description: string
    active: bool
    runner_type: string
    is_shared: Optional[bool]
    ip_address: string = Field(None)
