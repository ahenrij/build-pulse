"""AI Model Data Access Object."""

import logging

from app.dao.base import BaseDAO
from app.models import AIModel 
from app.schemas import AIModelCreate, AIModelUpdate


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class AIModelDAO(BaseDAO[AIModel, AIModelCreate, AIModelUpdate]):
    """AI Model DAO."""


ai_model = AIModelDAO(AIModel, AIModelCreate)
