"""Job models."""

from sqlalchemy import Column, BigInteger, String, Double, Boolean, Text
from sqlalchemy import Enum as SqlEnum
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.sql.sqltypes import TIMESTAMP

from app.db.base_class import Base
from app.enums import FlakyHatEnum


class Job(Base):
    """Job Model Class."""

    id = Column(BigInteger, primary_key=True, index=True, autoincrement=False)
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
    pipeline_id = Column(BigInteger)
    project_id = Column(BigInteger)
    # computed
    flaky = Column(Boolean, default=False)
    flaky_reason = Column(String(255))
    # virtual
    flaky_hat = Column(
        SqlEnum(FlakyHatEnum), default=FlakyHatEnum.NOT_PREDICTED, nullable=False
    )
    manifest = Column(JSONB, nullable=True)
    failure_category = Column(String(255), nullable=True)
