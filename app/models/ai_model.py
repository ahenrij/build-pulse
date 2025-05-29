"""AI model models."""

from sqlalchemy import Column, BigInteger, String, LargeBinary
from app.db.base_class import Base


class AI_model(Base):
    """AI_model Schema"""

    id = Column(BigInteger, primary_key=True, index=True, autoincrement=True)
    project_id = Column(BigInteger, nullable=False)
    version = Column(String(64), nullable=False)
    description = Column(String(255), nullable=True)
    model = Column(LargeBinary, nullable=False)
