"""Pipeline resource endpoints."""

from fastapi import APIRouter, Depends, status
from fastapi.responses import JSONResponse
from app.api import dependencies
from app import dao, schemas
from sqlalchemy.orm import Session
from app.services import GitLabApi


router = APIRouter(dependencies=[Depends(dependencies.token)])
gitlab_api = GitLabApi()


@router.post("/integrate")
async def integrate(
    *, db: Session = Depends(dependencies.get_db), job: schemas.JobCreate
):
    """Route that handles POST requests to process webhooks."""
    if job.finished_at is None:
        return JSONResponse(
            status_code=status.HTTP_425_TOO_EARLY,
            content={"detail": "Pipeline still running."},
        )
    job.logs = gitlab_api.get_log_file(job.project_id, job.id)
    saved_job = dao.job.create(db=db, obj_in=job)
    return saved_job
