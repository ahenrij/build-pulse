import os
import logging
import requests

from app.models import Pipeline
from .abstract_storage import AbstractStorage


LOGSTASH_ENDPOINT = os.getenv('LOGSTASH_ENDPOINT')


class ElasticStorage(AbstractStorage):
    """ElasticSearch storage class."""

    def __init__(self) -> None:
        """ElasticSearch storage constructor."""
        super().__init__()
        self._logger = logging.getLogger(__name__)

    def store(pipeline: Pipeline):
        """Store data through logstash pipeline"""
        headers = {'Content-type': 'application/json'}
        requests.post(LOGSTASH_ENDPOINT, headers=headers, data=pipeline.toJSON())