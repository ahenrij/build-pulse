"""Job Data Access Object."""

import logging
from typing import Optional
from sqlalchemy.orm import Session
from sqlalchemy import Integer, func, distinct

from app.broker import publisher
from app.utils.utils import clean_string
from app.dao.base import BaseDAO
from app.models import Job
from app.schemas import JobCreate, JobUpdate


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class JobDAO(BaseDAO[Job, JobCreate, JobUpdate]):
    """Job DAO."""

    def count(self, db: Session, project_id: int) -> int:
        """Count the number of jobs for `project_id`."""
        count = (
            db.query(func.count(self.model.id))  # noqa
            .filter(self.model.project_id == project_id)
            .scalar()
        )
        return int(count or 0)

    def last_id(self, db: Session, project_id: int) -> int:
        """Returns the last job ID for `project_id`."""
        max = (
            db.query(func.max(self.model.id))
            .filter(self.model.project_id == project_id)
            .scalar()
        )
        return int(max or 0)

    def logs(self, db: Session, project_id: int, job_id: int) -> Optional[str]:
        """Returns the logs of `job_id` in `project_id`."""
        logs = (
            db.query(self.model.logs)
            .filter(self.model.project_id == project_id)
            .filter(self.model.id == job_id)
            .filter(self.model.logs.is_not(None))
            .scalar()
        )
        return logs

    def update_logs(self, db: Session, project_id: int, job_id: int, logs: str):
        """Update the logs of `job_id` in `project_id`."""
        (
            db.query(self.model)
            .filter(self.model.project_id == project_id)
            .filter(self.model.id == job_id)
            .update({self.model.logs: clean_string(logs)}, synchronize_session=False)
        )
        db.commit()

    def update_flakiness(self, db: Session):
        """Update records to identify `flaky` jobs"""
        flaky_job_ids = db.scalars(
            db.query(func.unnest(func.array_agg(self.model.id), type_=Integer))  # noqa
            .where(self.model.status.in_(["success", "failed"]))
            .group_by(self.model.project_id, self.model.name, self.model.commit)
            .having(func.count(distinct(self.model.status)) == 2)  # noqa
        ).all()
        # Update records
        db.query(self.model).filter(self.model.id.in_(flaky_job_ids)).update(
            {self.model.flaky: True}, synchronize_session=False
        )
        db.commit()
        logger.info("%s flaky jobs updated", len(flaky_job_ids))

    def upsert(self, db: Session, objects: list[dict]) -> int:
        count = super().upsert(db, objects)
        publisher.broadcast(routing_key="project", data=objects)
        return count


job = JobDAO(Job, JobCreate)
