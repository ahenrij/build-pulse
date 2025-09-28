"""Agent Trace model."""

from sqlalchemy import Column, BigInteger, String, ARRAY
from sqlalchemy.dialects.postgresql import JSONB

from app.db.base_class import Base


class AgentTrace(Base):
    """Agent Trace Model Class."""

    __tablename__ = "agent_trace"

    id = Column(BigInteger, primary_key=True, index=True, autoincrement=True)
    prompt = Column(String, nullable=False)
    trace = Column(ARRAY(JSONB), nullable=False)
    execution_time_ms = Column(BigInteger, nullable=False)
    output = Column(String, nullable=True)
    sources = Column(ARRAY(String), nullable=True)
    job_id = Column(BigInteger, nullable=True)
