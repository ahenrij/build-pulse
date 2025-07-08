"""Job Data Access Object."""

import logging
from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import Integer, func, distinct
from app.filters import JobFilter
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

    def successful_jobs_without_logs(self, db: Session, project_id: int) -> List[Job]:
        """Returns jobs without logs in `project_id`."""
        return (
            db.query(self.model)
            .filter(self.model.project_id == project_id)
            .filter(self.model.status == "success")
            .filter(self.model.logs.is_(None))
            .all()
        )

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

    async def filter_jobs(self, db: Session, filter: JobFilter) -> List[Job]:
        """Query jobs using filter."""
        query = filter.filter(db.query(self.model))
        query = filter.sort(query)
        return db.execute(query).scalars().all()

    def get_jobs_for_project(self, db: Session, project_id: int) -> List[Job]:
        """Retrieve all jobs for a given project."""
        return db.query(self.model).filter(self.model.project_id == project_id).all()

    def update_manifest(self, db: Session, job_id: int, manifest: dict):
        """Update job with manifest data."""
        job = db.query(self.model).filter(self.model.id == job_id).first()
        if job:
            job.manifest = manifest
            db.commit()
            db.refresh(job)
        return job

    def get_job_by_id(self, db: Session, job_id: int):
        """Retrieve a job by id"""
        job = db.query(self.model).filter(self.model.id == job_id).first()
        return job


job = JobDAO(Job, JobCreate)
