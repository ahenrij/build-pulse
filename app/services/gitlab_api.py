"""GitLab API module."""

import logging
from typing import Optional
import requests
from app.core.config import settings
from app.utils import constants


class GitLabApi:
    """GitLab API class."""

    def __init__(self) -> None:
        """Gitlab API constructor."""
        self.base_url = settings.GITLAB_API_BASE_URL
        self.headers = {"PRIVATE-TOKEN": settings.GITLAB_PAT}
        self._logger = logging.getLogger(__name__)

    def get_log_file(self, project_id: int | str, job_id: int) -> Optional[str]:
        """Get a log (trace) of a specific job of a project.
        https://docs.gitlab.com/ee/api/jobs.html#get-a-log-file
        """
        if not self._is_available(project_id):
            self._logger.error("Project %s not found.", project_id)

        url = f"{self.base_url}/projects/{project_id}/jobs/{job_id}/trace"
        response = requests.get(
            url, headers=self.headers, timeout=constants.HTTP_REQUESTS_TIMEOUT
        )
        response.raise_for_status()

        logs = response.content.decode("utf-8")
        return logs

    def _is_available(self, project_id: int | str) -> bool:
        """Checks if the specified project is reachable."""
        url = f"{self.base_url}/projects/{project_id}"
        response = requests.get(
            url, headers=self.headers, timeout=constants.HTTP_REQUESTS_TIMEOUT
        )
        return response.status_code == 200


gitlab_api = GitLabApi()
