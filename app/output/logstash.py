import requests
from models.pipeline import Pipeline

def load_data(pipeline: Pipeline, logstash_endpoint: str):
    """Load data into the first persistence layer using Logstash"""
    headers = {'Content-type': 'application/json'}

    requests.post(logstash_endpoint, headers=headers, data=pipeline.toJSON())