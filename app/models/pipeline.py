"""Pipeline data model sent on status changes.

https://docs.gitlab.com/ee/user/project/integrations/webhook_events.html#pipeline-events
"""

import json
from typing import List, Optional
from pydantic import BaseModel

from app.storage import provider
from .commit import Commit
from .job import Job
from .project import Project


class PipelineInformation(BaseModel):
    """Model for pipeline data.
    
    https://docs.gitlab.com/ee/api/pipelines.html
    """
    id: int
    iid: int
    ref: str
    sha: str
    source: str
    status: str
    stages: List[str]
    created_at: Optional[str] = None
    finished_at: Optional[str] = None
    duration: Optional[str] = None
    variables: List[dict] = []


class Pipeline(BaseModel):
    object_attributes: PipelineInformation
    builds: List[Job]
    project: Project
    commit: Optional[Commit]

    def save(self) -> bool:
        """Saves the pipeline on storage"""
        storage = provider.new_instance()
        return storage.store(pipeline=self.json())

    def toJSON(self):
        return json.dumps(self, default=lambda o: o.__dict__, indent=4)
