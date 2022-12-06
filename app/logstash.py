import requests
from fastapi import HTTPException
from internal.pipeline import Pipeline

def check_connection(logstash_endpoint: str):
    res = requests.get(logstash_endpoint)
    print(res.content)

def load_data(pipeline: Pipeline, logstash_endpoint: str):
    """Load data into the first persistence layer using Logstash"""
    headers = {'Content-type': 'application/json'}

    try:
        requests.post(logstash_endpoint, headers=headers, data=pipeline.toJSON())
    except HTTPException:
        raise HTTPException(status_code=500, detail="Connection to logstash failed...")