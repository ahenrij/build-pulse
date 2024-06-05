"""Jobs Service Module."""

import logging
from tqdm import tqdm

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
        # add log and save to db
        for job_dict in tqdm(job_dicts, ncols=100):
            job_dict["logs"] = utils.read_file(
                f"{settings.DATA_OUTPUT_TMP_DIR}/logs/{project_id}/{job_dict['id']}.log"
            )
            job = Job(**job_dict)
            await Job.save(job)
        logger.info("%s jobs inserted for project %s", len(job_dicts), project_id)
        # TODO: Clean up disk space


async def insert(job: Job) -> Job:
    """Insert a new job into database."""
    await Job.insert(job)
    return await Job.find_one(Job.id == job.id)
