"""Pipeline resource endpoints."""

from fastapi import APIRouter, Depends, HTTPException, status
from app.api import dependencies
from app.models.pipeline import Pipeline
from pydantic import ValidationError
from requests import exceptions

from app.services import GitLabApi


router = APIRouter(dependencies=[Depends(dependencies.token)])
gitlab_api = GitLabApi()


@router.post("/webhook")
def extract_pipeline_data(pipeline: Pipeline):
    """Route that handles POST requests to process webhooks."""
    try:
        if pipeline.object_attributes.finished_at is None:
            raise HTTPException(
                status_code=status.HTTP_425_TOO_EARLY, detail="Pipeline still running."
            )
        for job in pipeline.builds:
            job.logs = gitlab_api.get_log_file(pipeline.project.id, job.id)
            job.project_id = pipeline.project.id
            job.pipeline_id = pipeline.object_attributes.id
        pipeline.save()

    except ValidationError:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY)
    except exceptions.RequestException:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Connection to logstash failed.",
        )
