"""Pipeline resource endpoints."""

import logging
from typing import List
from fastapi import APIRouter, Depends
from fastapi_filter import FilterDepends
from app.api import dependencies, responses
from app import schemas, dao
from sqlalchemy.orm import Session
from app.filters import JobFilter
from app.services.gitlab_api import GitLabApi
from app import services

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
router = APIRouter()
gitlab_api = GitLabApi()


@router.post("/integrate", dependencies=[Depends(dependencies.token)])
async def integrate(*, job: schemas.JobCreate):
    """Reverse API endpoint to process webhooks POST requests."""
    if job.finished_at is None:
        return responses.too_early("Pipeline still running.")
    job.logs = gitlab_api.get_log_file(job.project_id, job.id)
    try:
        # Integrate incoming data
        services.job.integrate_event_data(job=job)  # type: ignore[attr-defined]
        return responses.success("Data integrated")
    except Exception as e:
        logger.info(e)
        return responses.server_error("Error saving job in database")


@router.get("/", response_model=List[schemas.Job])
async def search_jobs(
    *,
    job_filter: JobFilter = FilterDepends(JobFilter),
    db: Session = Depends(dependencies.get_db)
):
    """Query jobs."""
    return await dao.job.filter_jobs(db, filter=job_filter)


@router.patch("/{job_id}", response_model=schemas.Job)
async def update_job(*, job_id, job_update_data: schemas.JobUpdate):
    """API endpoint to patch job."""
    return services.job.update_job(job_id, job_update_data)
