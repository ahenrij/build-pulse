"""Project Data Access Object."""

import logging

from app.dao.base import BaseDAO
from app.models import Project
from app.schemas import ProjectCreate, ProjectUpdate


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ProjectDAO(BaseDAO[Project, ProjectCreate, ProjectUpdate]):
    """Project DAO."""


project = ProjectDAO(Project, ProjectCreate)
