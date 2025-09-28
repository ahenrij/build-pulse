"""File Storage for collected build data."""

import logging

from sqlalchemy.orm import Session
from glbuild.storage.abstract_storage import AbstractStorage

from app.dao.job_dao import JobDAO
from app.dao.pipeline_dao import PipelineDAO


logging.basicConfig(level=logging.INFO)


class DatabaseStorage(AbstractStorage):
    """SQL Database Storage Class."""

    def __init__(self, db: Session, job_dao: JobDAO, pipeline_dao: PipelineDAO):
        """SQL Database storage constructor."""
        super().__init__()
        self._logger = logging.getLogger(__name__)
        self.db = db
        self.job_dao = job_dao
        self.pipeline_dao = pipeline_dao

    def ensure_storage_available(self):
        """Create data directories if not exists."""

    def logs_exists(self, project_id: int, job_id: int) -> bool:
        """Return if logs data exists for the job `job_id` in project `project_id`."""
        return self.job_dao.logs(self.db, project_id, job_id) is not None

    def save_logs(self, project_id: int, job_id: int, logs: str):
        """Save logs data for the job `job_id` in project `project_id`."""
        self.job_dao.update_logs(self.db, project_id, job_id, logs)

    def count_and_last_id(self, project_id: int) -> tuple[int, int]:
        count = self.job_dao.count(self.db, project_id)
        last_id = self.job_dao.last_id(self.db, project_id)
        return count, last_id

    def save_jobs(self, project_id: int, jobs: list[dict]) -> int:
        """Save newly collected jobs for project `project_id` and return count of new jobs."""
        return self.job_dao.upsert(self.db, jobs)

    def save_pipeline_config(
        self, project_id: int, pipeline_id: int, yaml_content: str
    ):
        """Save pipeline YAML configuration file for each pipeline run (not for each job)."""
        obj = {"id": pipeline_id, "config": yaml_content, "project_id": project_id}
        return self.pipeline_dao.upsert(self.db, [obj])
