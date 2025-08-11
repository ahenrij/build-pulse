"""Agent trace model."""

from sqlalchemy import Column, BigInteger, String, ARRAY
from app.db.base_class import Base
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import declared_attr


class AgentTrace(Base):
    """Agent Trace Schema"""

    @declared_attr.directive
    def __tablename__(cls) -> str:
        """Custom table name for the agent trace model."""
        return "agent_trace"

    id = Column(BigInteger, primary_key=True, index=True, autoincrement=True)
    prompt = Column(String, nullable=False)
    trace = Column(ARRAY(JSONB), nullable=False)
    execution_time_ms = Column(BigInteger, nullable=False)
    output = Column(String, nullable=True)
    sources = Column(ARRAY(String), nullable=True)
    job_id = Column(BigInteger, nullable=True)
