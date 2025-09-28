"""AIModel model."""

from sqlalchemy import Column, BigInteger, String, LargeBinary
from app.db.base_class import Base
from sqlalchemy import Enum as SqlEnum

from app.enums import ModelTypeEnum


class AIModel(Base):
    """AIModel Model Class."""

    __tablename__ = "ai_model"

    id = Column(BigInteger, primary_key=True, index=True, autoincrement=True)
    project_id = Column(BigInteger, nullable=False)
    version = Column(String(64), nullable=False)
    description = Column(String(255), nullable=True)
    model = Column(LargeBinary, nullable=False)
    type = Column(SqlEnum(ModelTypeEnum), nullable=False)
