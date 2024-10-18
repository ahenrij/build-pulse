"""Job models."""

from sqlalchemy import Column, Integer, String, Double, Boolean, Text
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.sql.sqltypes import TIMESTAMP

from app.db.base_class import Base


class Job(Base):
    """Job Schema"""

    id = Column(Integer, primary_key=True, index=True)
    stage = Column(String(64), nullable=False)
    name = Column(String(255), nullable=False)
    status = Column(String(64), nullable=False)
    branch = Column(String(255), nullable=False)
    created_at = Column(TIMESTAMP(timezone=True), nullable=False)
    started_at = Column(TIMESTAMP(timezone=True))
    finished_at = Column(TIMESTAMP(timezone=True))
    duration = Column(Double)
    queued_duration = Column(Double)
    failure_reason = Column(String(255))
    allow_failure = Column(Boolean)
    logs = Column(Text)
    user = Column(JSONB)
    commit = Column(JSONB)
    runner = Column(JSONB)
    environment = Column(String(255))
    pipeline_id = Column(Integer)
    project_id = Column(Integer)
