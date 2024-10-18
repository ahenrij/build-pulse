"""Runner models."""

from typing import Optional
from pydantic import BaseModel, Field


class Runner(BaseModel):
    """Runner Schema"""

    id: int
    description: str
    active: bool
    runner_type: Optional[str]
    is_shared: Optional[bool]
    ip_address: Optional[str] = Field(None)
