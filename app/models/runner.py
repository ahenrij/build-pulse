"""Runner models."""

from pydantic import BaseModel


class Runner(BaseModel):
    """Runner Schema"""

    id: int
    description: str
    active: bool
    runner_type: str
    is_shared: bool
    ip_address: str
