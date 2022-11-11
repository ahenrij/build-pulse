import requests
from dependencies import get_token_header, set_gpat_header_token
from fastapi import APIRouter, Depends
from internal.pipeline import Pipeline

router = APIRouter(
    prefix="/pipelines",
    tags=["pipelines"],
    dependencies=[Depends(get_token_header)]
)

@router.post("/data-extraction")
def extract_pipeline_data(pipeline: Pipeline):
    """Route that allows POST requests from webhooks"""
    #TODO: Handle duplicates

    if(pipeline.object_attributes.status == 'running'):
        #We want to wait for the pipeline to be ran to extract its data
        print("PIPELINE RUNNING:", pipeline)
        return

    endpoint = "https://gitlab.com/api/v4/projects/" + str(pipeline.project.id)
    print(endpoint)

    for job in pipeline.builds:
        req = endpoint + '/jobs/' + str(job.id) + '/trace'
        logs = requests.get(req, headers=set_gpat_header_token()).content.decode('utf-8')
        job.logs = logs
        print(pipeline.json())
    
    #TODO: Find a way to persist this data





