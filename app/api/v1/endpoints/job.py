"""Pipeline resource endpoints."""

from fastapi import APIRouter, Depends, status
from fastapi.responses import JSONResponse
from app.api import dependencies
from app import dao, schemas
from sqlalchemy.orm import Session
from app.services import gitlab_api, job as job_service


router = APIRouter(dependencies=[Depends(dependencies.token)])


@router.post("/integrate")
async def integrate(
    *, db: Session = Depends(dependencies.get_db), job: schemas.JobCreate
):
    """Reverse API endpoint to process webhooks POST requests."""
    if job.finished_at is None:
        return JSONResponse(
            status_code=status.HTTP_425_TOO_EARLY,
            content={"detail": "Pipeline still running."},
        )
    # Integrate incoming data
    job.logs = gitlab_api.get_log_file(job.project_id, job.id)
    saved_job = dao.job.create(db=db, obj_in=job)
    # Run post-processing
    job_service.post_processing()
    return saved_job
