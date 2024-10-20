"""Job Data Access Object."""

import logging
from fastapi.encoders import jsonable_encoder
from sqlalchemy import Integer, func, distinct
from sqlalchemy.orm import Session
from tqdm import tqdm

from app import utils
from app.dao.base import BaseDAO
from app.models import Job
from app.schemas import JobCreate, JobUpdate
from app.core.config import settings


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class JobDAO(BaseDAO[Job, JobCreate, JobUpdate]):
    """Job DAO."""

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

    def bulk_upsert(self, db: Session):
        """Update/Insert JSON jobs saved on disk."""
        logger.info("Starting database updates...")
        for project_id in settings.GITLAB_PROJECTS:
            job_dicts: list[dict] = utils.read_json_file(
                f"{settings.DATA_OUTPUT_TMP_DIR}/jobs_{project_id}.json"
            )
            # Create a dictionnary mapping each id to its job dict.
            jobs = {}
            for job in tqdm(job_dicts, ncols=100):
                job["logs"] = utils.read_file(
                    f"{settings.DATA_OUTPUT_TMP_DIR}/logs/{project_id}/{job['id']}.log"
                )
                obj_in_data = jsonable_encoder(JobCreate(**job))
                jobs[job["id"]] = self.model(**obj_in_data)  # type: ignore

            # Only merge those jobs which already exist in the database
            for job in (
                db.query(self.model).filter(self.model.id.in_(jobs.keys())).all()
            ):
                db.merge(jobs.pop(job.id))

            # Only add the jobs which did not exist in the database
            db.add_all(jobs.values())
            db.commit()
            # TODO: Clean up disk space
            logger.info("%s jobs inserted for project %s", len(job_dicts), project_id)


job = JobDAO(Job)
