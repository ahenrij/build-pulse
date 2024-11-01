"""Project Service Module."""

import json
import logging
import gitlab

from app.db.session import SessionLocal
from app.core.config import settings
from app import dao


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ProjectService:
    """Project Service Class."""

    def update_projects(self):
        """Update projects metadata."""
        gl = gitlab.Gitlab(settings.GITLAB_BASE_URL, private_token=settings.GITLAB_PAT)
        projects: list[dict] = []  # type: ignore

        for project_id in settings.GITLAB_PROJECTS:
            gl_project = gl.projects.get(project_id)
            project: dict = json.loads(gl_project.to_json())  # type: ignore
            project["languages"] = gl_project.languages()
            projects.append(project)

        with SessionLocal() as db:
            dao.project.upsert(db, projects)

        logger.info("Projects information updated")


project = ProjectService()
