"""General models for the PostgreSQL database."""

from sqlalchemy import Column, Integer, JSON
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm.decl_api import DeclarativeMeta
import os

Base: DeclarativeMeta = declarative_base()


class Job(Base):
    """Job model for PostgreSQL database."""

    __tablename__ = os.environ.get("POSTGRES_TABLE_NAME")
    id = Column(Integer, primary_key=True, autoincrement=True)
    data = Column(JSON)


def create_tables(engine):
    """Create tables in the database."""
    Base.metadata.create_all(engine)
