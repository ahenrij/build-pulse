"""File Storage for collected build data."""

import logging

from sqlalchemy.orm import Session

from app.dao.job_dao import JobDAO
from .abstract_storage import AbstractStorage


logging.basicConfig(level=logging.INFO)


class DatabaseStorage(AbstractStorage):
    """SQL Database Storage Class."""

    def __init__(self, db: Session, dao: JobDAO):
        """SQL Database storage constructor."""
        super().__init__()
        self._logger = logging.getLogger(__name__)
        self.db = db
        self.dao = dao

    def ensure_storage_available(self):
        """Create data directories if not exists."""

    def logs_exists(self, project_id: int, job_id: int) -> bool:
        """Return if logs data exists for the job `job_id` in project `project_id`."""
        return self.dao.logs(self.db, project_id, job_id) is not None

    def save_logs(self, project_id: int, job_id: int, logs: str):
        """Save logs data for the job `job_id` in project `project_id`."""
        self.dao.update_logs(self.db, project_id, job_id, logs)

    def count_and_last_id(self, project_id: int) -> tuple[int, int]:
        count = self.dao.count(self.db, project_id)
        last_id = self.dao.last_id(self.db, project_id)
        return count, last_id

    def save_jobs(self, project_id: int, jobs: list[dict]) -> int:
        """Save newly collected jobs for project `project_id` and return count of new jobs."""
        return self.dao.upsert(self.db, jobs)
