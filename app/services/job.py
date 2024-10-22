"""Job Service Module."""

import logging
import glbuild

from app.db.session import SessionLocal
from app.core.config import settings
from app import dao

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class JobService:
    """Job Service Class."""

    def collect_and_integrate(self):
        """Collect and integrate job data from projects."""
        glb = glbuild.GitLabBuild(
            base_url=settings.GITLAB_BASE_URL,
            token=settings.GITLAB_PAT,
            projects=settings.GITLAB_PROJECTS,
        )
        completed = glb.start(
            n=settings.GITLAB_MAX_HISTORICAL_BUILDS,
            output=settings.DATA_OUTPUT_TMP_DIR,
            refresh=True,
        )
        if not completed:
            logger.warning("Data collection did not complete successfully")
            return
        # integrate
        with SessionLocal() as db:
            dao.job.bulk_upsert(db)
            dao.job.update_flakiness(db)


job = JobService()
