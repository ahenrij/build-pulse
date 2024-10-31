"""Job Service Module."""

import logging
import glbuild

from app.broker import publisher
from app.db.session import SessionLocal
from app.core.config import settings
from app import dao
from app import storage

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class JobService:
    """Job Service Class."""

    def collect_and_integrate(self):
        """Collect and integrate job data from projects."""
        with SessionLocal() as db:
            glb = glbuild.GitLabBuild(
                base_url=settings.GITLAB_BASE_URL,
                token=settings.GITLAB_PAT,
                projects=settings.GITLAB_PROJECTS,
                only_failure_logs=True,
                storage=storage.DatabaseStorage(db, dao.job),
            )
            completed = glb.start(
                n_last=settings.GITLAB_MAX_HISTORICAL_BUILDS,
                refresh=True,
            )
            if not completed:
                logger.warning("Data collection did not complete successfully")
                return
            # Run post processing on successful completion
            self.post_processing()

    def post_processing(self):
        """Post-process data after integration."""
        # Compute metrics
        with SessionLocal() as db:
            dao.job.update_flakiness(db)
        # Broadcast new data is available
        publisher.broadcast(routing_key="jobs", message="new data available")


job = JobService()
