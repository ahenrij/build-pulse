"""Pipeline model."""

from sqlalchemy import BigInteger, Column, Text
from app.db.base_class import Base


class Pipeline(Base):
    """Pipeline Model Class."""

    id = Column(BigInteger, primary_key=True, index=True, autoincrement=False)
    config = Column(Text, nullable=False)  # YAML config file content
    project_id = Column(BigInteger)
