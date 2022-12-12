import requests
from fastapi import HTTPException
from models.pipeline import Pipeline

def check_connection(logstash_endpoint: str):
    result = requests.get(logstash_endpoint)
    return result.status_code == 200

def load_data(pipeline: Pipeline, logstash_endpoint: str):
    """Load data into the first persistence layer using Logstash"""
    headers = {'Content-type': 'application/json'}

    try:
        requests.post(logstash_endpoint, headers=headers, data=pipeline.toJSON())
    except HTTPException:
        print("raise exception logstash")
        raise HTTPException