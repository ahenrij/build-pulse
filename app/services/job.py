"""Job Service Module."""

import logging
import glbuild
from sqlalchemy.orm import Session
from tqdm import tqdm

from app.broker import publisher
from app.db.session import SessionLocal
from app.core.config import settings
from app import dao
from app import storage
from app.schemas.job import JobCreate


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class JobService:
    """Job Service Class."""

    def collect_and_integrate(self):
        """Collect and integrate historical job data from projects."""
        with SessionLocal() as db:
            glb = glbuild.GitLabBuild(
                base_url=settings.GITLAB_BASE_URL,
                token=settings.GITLAB_PAT,
                projects=settings.GITLAB_PROJECTS,
                only_failure_logs=False,
                storage=storage.DatabaseStorage(db, dao.job),
            )
            completed = glb.start(
                n_last=settings.GITLAB_MAX_HISTORICAL_BUILDS,
                refresh=True,
            )
            if not completed:
                logger.warning("Data collection did not complete successfully")
                return
            self.post_processing(db)

    def update_logs(self):
        """Update logs collection."""
        with SessionLocal() as db:
            glb = glbuild.GitLabBuild(
                base_url=settings.GITLAB_BASE_URL,
                token=settings.GITLAB_PAT,
                projects=settings.GITLAB_PROJECTS,
                only_failure_logs=False,
                storage=storage.DatabaseStorage(db, dao.job),
            )
            for project_id in settings.GITLAB_PROJECTS:
                logger.info("Updating logs for project %s...", project_id)
                jobs = dao.job.successful_jobs_without_logs(db, project_id)
                for job in tqdm(jobs):
                    logs = glb._GitLabBuild__retrieve_job_logs(  # noqa
                        project_id, job.id
                    )
                    if logs is not None:
                        glb.storage.save_logs(project_id, job.id, logs)
        logger.info("Success logs update completed!")

    def integrate_event_data(self, job: JobCreate):
        """Integrate real time job data on state change."""
        with SessionLocal() as db:
            dao.job.create(db=db, obj_in=job)
            self.post_processing(db)

    def post_processing(self, db: Session):
        """Post-process data after integration."""
        # Compute metrics
        dao.job.update_flakiness(db)
        # Broadcast new data is available
        publisher.broadcast(routing_key="jobs", message="new data available")


job = JobService()
