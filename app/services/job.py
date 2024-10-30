"""Job Service Module."""

import logging
import glbuild

from app.db.session import SessionLocal
from app.core.config import settings
from app import dao
from app.storage.sql_db_storage import SQLDbStorage

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class JobService:
    """Job Service Class."""

    def update_projects(self):
        """Update projects metadata."""

    def collect_and_integrate(self):
        """Collect and integrate job data from projects."""
        with SessionLocal() as db:
            glb = glbuild.GitLabBuild(
                base_url=settings.GITLAB_BASE_URL,
                token=settings.GITLAB_PAT,
                projects=settings.GITLAB_PROJECTS,
                only_failure_logs=True,
                storage=SQLDbStorage(db, dao.job),
            )
            completed = glb.start(
                n_last=settings.GITLAB_MAX_HISTORICAL_BUILDS,
                refresh=True,
            )
            if not completed:
                logger.warning("Data collection did not complete successfully")
                return
            # integrate
            dao.job.update_flakiness(db)


job = JobService()
