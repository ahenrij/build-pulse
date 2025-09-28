"""Project model."""

from sqlalchemy import TIMESTAMP, Integer, BigInteger, Column, String
from sqlalchemy.dialects.postgresql import JSONB
from app.db.base_class import Base


class Project(Base):
    """Project Model Class."""

    id = Column(BigInteger, primary_key=True, index=True, autoincrement=False)
    name = Column(String(255), nullable=False)
    description = Column(String(1024))
    default_branch = Column(String(255), nullable=False)
    languages = Column(JSONB)
    star_count = Column(Integer)
    forks_count = Column(Integer)
    created_at = Column(TIMESTAMP(timezone=True), nullable=False)
    last_activity_at = Column(TIMESTAMP(timezone=True), nullable=False)
