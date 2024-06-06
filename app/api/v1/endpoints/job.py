"""Pipeline resource endpoints."""

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.responses import JSONResponse
from app.api import dependencies
from app.models.job import Job
from app.services import jobs_service as service
from app.services import GitLabApi


router = APIRouter(dependencies=[Depends(dependencies.token)])
gitlab_api = GitLabApi()


@router.post("/ingest")
async def ingest_job_data(job: Job):
    """Route that handles POST requests to process webhooks."""
    try:
        if job.finished_at is None:
            return JSONResponse(
                status_code=status.HTTP_425_TOO_EARLY,
                content={"detail": "Pipeline still running."},
            )
        job.logs = gitlab_api.get_log_file(job.project_id, job.id)
        await service.save(job=job)
    except Exception as e:
        raise HTTPException(  # noqa
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e.__cause__),
        )
