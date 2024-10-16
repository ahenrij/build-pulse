"""General models for the SQL database."""

from sqlalchemy import Column, Integer, JSON

from app.db.session import Base


class JsonJobs(Base):
    """Json Jobs model."""

    __tablename__ = "json_jobs"

    id = Column(Integer, primary_key=True, index=True)
    json = Column(JSON, nullable=False)
