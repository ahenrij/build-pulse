"""Agent trace Models."""

from pydantic import BaseModel, Field, ConfigDict
from app.schemas.base import string


class AgentTraceBase(BaseModel):
    """Agent Trace Schema"""

    prompt: string = Field(...)
    trace: list[dict] = Field(...)
    execution_time_ms: int = Field(...)
    output: string = None
    sources: list[string] = []
    job_id: int = Field(...)


class AgentTraceCreate(AgentTraceBase):
    """Agent Trace Create Schema."""


class AgentTraceUpdate(AgentTraceBase):
    """Agent Trace Update Schema."""


class AgentTraceInDB(AgentTraceBase):
    """Agent Trace in Database."""

    model_config = ConfigDict(from_attributes=True)


class AgentTrace(AgentTraceInDB):
    """Agent Trace Schema."""
