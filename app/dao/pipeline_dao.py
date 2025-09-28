"""Pipeline Data Access Object."""

import logging

from app.dao.base import BaseDAO
from app.models import Pipeline
from app.schemas import PipelineCreate, PipelineUpdate


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class PipelineDAO(BaseDAO[Pipeline, PipelineCreate, PipelineUpdate]):
    """Pipeline DAO."""


pipeline = PipelineDAO(Pipeline, PipelineCreate)
