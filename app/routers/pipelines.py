
import requests
from dependencies import (check_endpoint, get_token_header,
                          set_gpat_header_token)
from fastapi import APIRouter, Depends, HTTPException
from models.pipeline import Pipeline
from output.logstash import load_data
from pydantic import ValidationError
from requests import exceptions

router = APIRouter(
    prefix="/pipelines",
    tags=["pipelines"],
    dependencies=[Depends(get_token_header)]
)       

GITLAB_ROOT_ENDPOINT = "https://gitlab.com/api/v4/projects/"

def extract_job_logs(job_id: int, endpoint: str):
    """Extracts a job's logs from a GitLab endpoint"""

    req = f"{endpoint}/jobs/{str(job_id)}/trace"
    logs = requests.get(req, headers=set_gpat_header_token()).content.decode('utf-8')
    return logs


@router.post("/data-extraction")
def extract_pipeline_data(pipeline: Pipeline):
    """Route that handles POST requests to process webhooks."""

    try:
        if(pipeline.object_attributes.finished_at is None):
            #wait for the pipeline to be ran before extracting its data
            return

        endpoint = GITLAB_ROOT_ENDPOINT + str(pipeline.project.id)

        if not check_endpoint(endpoint):
            raise HTTPException(status_code=404, detail="Project not found")
               
        for job in pipeline.builds:
            print(job.id)
            job.logs = extract_job_logs(job.id, endpoint)

        pipeline.json()
        load_data(pipeline)
    except ValidationError:
        raise HTTPException(status_code=422, detail="Unprocessable entity...")
    except (exceptions.RequestException):
        raise HTTPException(status_code=500, detail="Connection to logstash failed...")