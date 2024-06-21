"""General models for the PostgreSQL database."""

from typing import Any
from sqlalchemy import Column, Integer
from sqlalchemy.ext.declarative import declarative_base, declared_attr
from sqlalchemy.orm.decl_api import DeclarativeMeta
from sqlalchemy.dialects.postgresql import JSONB
from dotenv import load_dotenv


load_dotenv()


class BaseCls:
    """Models Base Class."""

    id: Any
    __name__: str

    # Generate __tablename__ automatically
    @declared_attr
    def __tablename__(cls) -> str:  # noqa
        return cls.__name__.lower()


Base: DeclarativeMeta = declarative_base(cls=BaseCls)  # type: ignore


class Job(Base):
    """Job model for PostgreSQL database."""

    id = Column(Integer, primary_key=True, autoincrement=True)
    data = Column(JSONB)


def create_tables(engine):
    """Create tables in the database."""
    Base.metadata.create_all(engine)
