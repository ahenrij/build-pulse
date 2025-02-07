"""Job Service Module."""
import yaml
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
import json


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class IgnoreUnknownTagsLoader(yaml.SafeLoader):
    """Custom YAML loader that ignores unknown GitLab-specific tags like !reference."""

def unknown_tag_constructor(loader, node):
    """Ignore unknown YAML tags and return their raw string representation."""
    return loader.construct_scalar(node) if isinstance(node, yaml.ScalarNode) else None

# Register the constructor to ignore `!reference` and other unknown tags
IgnoreUnknownTagsLoader.add_constructor(None, unknown_tag_constructor)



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
            self.store_manifests(db, glb)    
            self.post_processing(db)
      

    def store_manifests(self, db: Session, glb):
        """Retrieve and store the YAML manifest files for jobs."""
        for project_id in settings.GITLAB_PROJECTS:
            logger.info(f"Fetching manifests for project {project_id}...")

            jobs = dao.job.get_jobs_for_project(db, project_id)  # Fetch jobs for project

            for job in jobs:
                if not job.branch:
                    logger.warning(f"Skipping job {job.id} - No branch information.")
                    continue

                if not job.commit or "id" not in job.commit or not job.commit["id"]:
                    logger.warning(f"Skipping job {job.id} - No valid commit SHA found.")
                    continue

                commit_sha = job.commit["id"]
                logger.info(f"Fetching YAML for project {project_id}, commit {commit_sha}...")

                # Fetch YAML File
                manifest_yaml = glb.retrieve_pipeline_yaml(project_id, commit_sha)

                if manifest_yaml:
                    try:
                        # Convert YAML to a Python dictionary while ignoring unknown tags
                        yaml_dict = yaml.load(manifest_yaml, Loader=IgnoreUnknownTagsLoader)

                        # Convert to JSON
                        json_data = json.dumps(yaml_dict, indent=2)  

                        # Store in JSONB column
                        dao.job.update_manifest(db, job.id, json_data)

                        logger.info(f"Manifest stored as JSONB for job {job.id} (Branch: {job.branch}).")

                    except yaml.YAMLError as e:
                        logger.warning(f"Skipping job {job.id} - YAML parsing error: {e}")

                else:
                    logger.warning(f"Failed to retrieve YAML for job {job.id} on branch {job.branch}")

            logger.info("Manifest files successfully stored!")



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
