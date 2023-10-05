import logging
import requests

from app.models import Pipeline
from app.core.config import settings
from .abstract_storage import AbstractStorage


class ElasticStorage(AbstractStorage):
    """ElasticSearch storage class."""

    def __init__(self) -> None:
        """ElasticSearch storage constructor."""
        super().__init__()
        self._logger = logging.getLogger(__name__)

    def store(self, pipeline: Pipeline) -> bool:
        """Store data through logstash."""
        headers = {"Content-type": "application/json"}
        try:
            requests.post(
                settings.LOGSTASH_URI, headers=headers, data=pipeline.toJSON()
            )
            return True
        except Exception as e:
            self._logger.error("Storing pipeline failed. Error: %s", e)
        return False
