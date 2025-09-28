"""Job Service Module."""

import logging
from glbuild import GitLabBuild
from tqdm import tqdm
from sqlalchemy.orm import Session

from app.broker import publisher
from app.db.session import SessionLocal
from app.core.config import settings
from app import dao, storage
from app.schemas.job import JobCreate


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class JobService:
    """Job Service Class."""

    def collect_and_integrate(self):
        """Collect and integrate historical job data from projects."""
        with SessionLocal() as db:
            glb = self._get_gitlab_build(db)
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
            glb = self._get_gitlab_build(db)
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

    def update_job(self, job_id, job_update_data):
        """Update job data by id"""
        with SessionLocal() as db:
            job = dao.job.get_job_by_id(db, job_id)
            return dao.job.update(db=db, db_obj=job, obj_in=job_update_data)

    def _get_gitlab_build(self, db: Session) -> GitLabBuild:
        """Factory for GitLabBuild with injected settings and storage."""
        return GitLabBuild(
            base_url=settings.GITLAB_BASE_URL,
            token=settings.GITLAB_PAT,
            projects=settings.GITLAB_PROJECTS,
            only_failure_logs=settings.COLLECT_ONLY_FAILURE_LOGS,
            storage=storage.DatabaseStorage(db, dao.job, dao.pipeline),
            extract_config_file_versions=settings.EXTRACT_CONFIG_FILE_VERSIONS,
        )


job = JobService()
