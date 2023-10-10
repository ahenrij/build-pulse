import logging
import requests

from app.core.config import settings
from .abstract_storage import AbstractStorage


class ElasticStorage(AbstractStorage):
    """ElasticSearch storage class."""

    def __init__(self) -> None:
        """ElasticSearch storage constructor."""
        super().__init__()
        self._logger = logging.getLogger(__name__)
        self.logstash_uri = settings.LOGSTASH_URI

    def store(self, pipeline: any) -> bool:
        """Store data through logstash."""
        headers = {"Content-type": "application/json"}
        try:
            res = requests.post(self.logstash_uri, headers=headers, data=pipeline)
            self._logger.info("Storing pipeline status code: %s" % res.status_code)
            return True
        except Exception as e:
            self._logger.error("Storing pipeline failed. Error: %s", e)
        return False
