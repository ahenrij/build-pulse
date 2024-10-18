"""Job Data Access Object."""

import logging
from fastapi.encoders import jsonable_encoder
import simplejson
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

    def bulk_upsert(self, db: Session):
        """Update/Insert JSON jobs saved on disk."""
        logger.info("Starting database updates...")
        for project_id in settings.GITLAB_PROJECTS:
            job_dicts: list[dict] = utils.read_json_file(
                f"{settings.DATA_OUTPUT_TMP_DIR}/jobs_{project_id}.json"
            )
            # Convert nan values to null for model validation
            job_dicts = simplejson.loads(simplejson.dumps(job_dicts, ignore_nan=True))
            # Create a dictionnary mapping each job_id to its job dict.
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
                db.merge(jobs.pop(job["id"]))

            # Only add the jobs which did not exist in the database
            db.add_all(jobs.values())
            db.commit()
            logger.info("%s jobs inserted for project %s", len(job_dicts), project_id)
            # TODO: Clean up disk space


job = JobDAO(Job)
