"""Project Service Module."""

import logging
from fastapi.encoders import jsonable_encoder
import gitlab

from app.db.session import SessionLocal
from app.core.config import settings
from app import dao
from app.schemas.project import ProjectCreate

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ProjectService:
    """Project Service Class."""

    def update_projects(self):
        """Update projects metadata."""
        gl = gitlab.Gitlab(
            settings.GITLAB_API_BASE_URL, private_token=settings.GITLAB_PAT
        )
        with SessionLocal() as db:
            for project_id in settings.GITLAB_PROJECTS:
                gl_project = gl.projects.get(project_id)
                project = gl_project.to_json()
                project["languages"] = gl_project.languages()
                dao.project.create(
                    db, obj_in=jsonable_encoder(ProjectCreate(**project))
                )


project = ProjectService()
