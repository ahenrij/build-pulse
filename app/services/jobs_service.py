"""Jobs Service Module."""

import logging
from typing import List
from app import utils
from app.models.job import Job
from app.core.config import settings


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


async def populate(completed: bool):
    """Populate database using jobs data folder.

    Params
    ------
        completed (bool): data collection result.
    """
    if not completed:
        logger.warning("Data collection did not complete successfully")
        return

    logger.info("Starting database updates...")
    for project_id in settings.GITLAB_PROJECTS:
        job_dicts: list[dict] = utils.read_json_file(
            f"{settings.DATA_OUTPUT_TMP_DIR}/jobs_{project_id}.json"
        )
        jobs = [Job(**job) for job in job_dicts]
        count = await bulk_insert(jobs)
        logger.info("%s jobs inserted for project %s", count, project_id)


async def insert(job: Job) -> Job:
    """Insert a new job into database."""
    await Job.insert(job)
    return await Job.find_one(Job.id == job.id)


async def bulk_insert(jobs: List[Job]) -> int:
    """Insert a list of jobs"""
    result = await Job.insert_many(jobs)
    return len(result.inserted_ids)
