
import requests
from dependencies import (LOGSTASH_ENDPOINT,
                          get_token_header, set_gpat_header_token)
from fastapi import APIRouter, Depends, Response
from internal.pipeline import Pipeline
from pydantic import ValidationError

router = APIRouter(
    prefix="/pipelines",
    tags=["pipelines"],
    dependencies=[Depends(get_token_header)]
)

def load_data(pipeline: Pipeline):
    """Load data into the first persistence layer using Logstash"""
    headers = {'Content-type': 'application/json'}
    try:
        logstash_endpoint = LOGSTASH_ENDPOINT
        requests.post(logstash_endpoint, headers=headers, data=pipeline.toJSON())
    except requests.exceptions.ConnectionError:
        print("Connection to Logstash failed.")
        raise requests.exceptions.ConnectionError
        

@router.post("/data-extraction")
def extract_pipeline_data(pipeline: Pipeline, response: Response):
    """Route that handles POST requests from webhooks. Returns status 200 to avoid repeated webhooks from GitLab."""
    try:
        if(pipeline.object_attributes.finished_at == None):
            #We want to wait for the pipeline to be ran to extract its data
            return


        endpoint = f"https://gitlab.com/api/v4/projects/{str(pipeline.project.id)}"

        for job in pipeline.builds:
            req = f"{endpoint}/jobs/{str(job.id)}/trace"
            logs = requests.get(req, headers=set_gpat_header_token()).content.decode('utf-8')
            job.logs = logs
        
        pipeline.json()
        load_data(pipeline)

    except (ValidationError, requests.exceptions.ConnectionError) as error:
        error.with_traceback(None)
        return