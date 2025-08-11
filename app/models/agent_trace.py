"""Agent trace model."""

from sqlalchemy import Column, BigInteger, String, ARRAY
from app.db.base_class import Base
from sqlalchemy.dialects.postgresql import JSONB


class AgentTrace(Base):
    """Agent Trace Schema"""

    __tablename__: str = "agent_trace"

    id = Column(BigInteger, primary_key=True, index=True, autoincrement=True)
    prompt = Column(String, nullable=False)
    trace = Column(ARRAY(JSONB), nullable=False)
    execution_time_ms = Column(BigInteger, nullable=False)
    output = Column(String, nullable=True)
    sources = Column(ARRAY(String), nullable=True)
    job_id = Column(BigInteger, nullable=True)
