"""Pipeline resource endpoints."""

from fastapi import APIRouter, Depends
from app.api import dependencies, responses
from app import schemas
from sqlalchemy.orm import Session
from app.services import gitlab_api, job as job_service


router = APIRouter(dependencies=[Depends(dependencies.token)])


@router.post("/integrate")
async def integrate(
    *, _: Session = Depends(dependencies.get_db), job: schemas.JobCreate
):
    """Reverse API endpoint to process webhooks POST requests."""
    if job.finished_at is None:
        return responses.too_early("Pipeline still running.")
    job.logs = gitlab_api.get_log_file(job.project_id, job.id)
    try:
        # Integrate incoming data
        job_service.integrate_event_data(job=job)
        return responses.success("Data integrated")
    except:
        return responses.server_error("Error saving job in database")
