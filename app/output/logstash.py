import os
import requests

from app.models.pipeline import Pipeline


LOGSTASH_ENDPOINT = os.getenv('LOGSTASH_ENDPOINT')


def load_data(pipeline: Pipeline):
    """Load data into the first persistence layer using Logstash"""
    if LOGSTASH_ENDPOINT == "":
        raise ValueError("Unable to find Logstash endpoint in the configuration file...")

    headers = {'Content-type': 'application/json'}

    requests.post(LOGSTASH_ENDPOINT, headers=headers, data=pipeline.toJSON())