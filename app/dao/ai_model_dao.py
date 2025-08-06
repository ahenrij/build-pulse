"""AI Model Data Access Object."""

import logging

from sqlalchemy.orm import Session
from app.dao.base import BaseDAO
from app.models import AIModel
from app.schemas import AIModelCreate, AIModelUpdate
from typing import List, Optional
from app.filters import AIModelFilter

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class AIModelDAO(BaseDAO[AIModel, AIModelCreate, AIModelUpdate]):
    """AI Model DAO."""

    async def filter_ai_models(
        self, db: Session, filter: AIModelFilter
    ) -> List[AIModel]:
        """Query ai model using filter."""
        query = filter.filter(db.query(self.model))
        query = filter.sort(query)
        return db.execute(query).scalars().all()

    def insert_model(
        self, db: Session, obj_in: AIModelCreate, raw_bytes: bytes
    ) -> AIModel:
        """Insert ai model."""
        model_data = obj_in.model_dump()
        db_obj = AIModel(**model_data)
        db_obj.model = raw_bytes
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def get_last_model(self, db: Session, project_id, model_type) -> AIModel:
        """Query last ai model for a project."""
        return (
            db.query(self.model)
            .filter(self.model.project_id == project_id)
            .filter(self.model.model_type == model_type)
            .order_by(self.model.version.desc())
            .first()
        )

    def all_versions(
        self, db: Session, project_id: int, model_type: str
    ) -> Optional[List[str]]:
        """Returns the ai model versions for `project_id`."""
        versions = [
            row[0]
            for row in (
                db.query(self.model.version)
                .filter(self.model.project_id == project_id)
                .filter(self.model.model_type == model_type)
                .all()
            )
        ]

        return versions


ai_model = AIModelDAO(AIModel, AIModelCreate)
