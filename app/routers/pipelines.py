
import logstash
import requests
from dependencies import (LOGSTASH_ENDPOINT, get_token_header,
                          set_gpat_header_token)
from fastapi import APIRouter, Depends, HTTPException, Response
from models.pipeline import Pipeline
from pydantic import ValidationError

router = APIRouter(
    prefix="/pipelines",
    tags=["pipelines"],
    dependencies=[Depends(get_token_header)]
)       

def check_endpoint(endpoint: str):
    resp = requests.get(endpoint, headers=set_gpat_header_token())
    return resp.status_code == 200

def extract_job_logs(endpoint: str, job_id: int):
    req = f"{endpoint}/jobs/{str(job_id)}/trace"
    logs = requests.get(req, headers=set_gpat_header_token()).content.decode('utf-8')
    return logs

@router.post("/data-extraction")
def extract_pipeline_data(pipeline: Pipeline):
    """Route that handles POST requests from webhooks. Returns status 200 to avoid repeated webhooks from GitLab."""
    try:
        if(pipeline.object_attributes.finished_at == None):
            #We want to wait for the pipeline to be ran to extract its data
            return

        endpoint = f"https://gitlab.com/api/v4/projects/{str(pipeline.project.id)}"

        if check_endpoint(endpoint):
            for job in pipeline.builds:
                req = f"{endpoint}/jobs/{str(job.id)}/trace"
                logs = requests.get(req, headers=set_gpat_header_token()).content.decode('utf-8')
                job.logs = logs
        else:
            raise HTTPException(status_code=404, detail="Project not found")
            
        pipeline.json()
        print(pipeline)

        logstash.load_data(pipeline, LOGSTASH_ENDPOINT)

    except ValidationError:
        raise HTTPException(status_code=422, detail="Unprocessable entity...")
    except HTTPException:
        raise HTTPException(status_code=500, detail="Connection to logstash failed...")