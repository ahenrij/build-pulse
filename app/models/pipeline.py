"""Pipeline data model sent on status changes.

https://docs.gitlab.com/ee/user/project/integrations/webhook_events.html#pipeline-events
"""

import json
from typing import List, Optional
from pydantic import BaseModel, Field

from app.storage import provider
from .commit import Commit
from .job import Job
from .project import Project
from .user import User


class Runner(BaseModel):
    """Runner Schema"""

    id: int
    description: str
    active: bool
    runner_type: str
    is_shared: bool


class Pipeline(BaseModel):
    """Model for pipeline data.

    https://docs.gitlab.com/ee/api/pipelines.html
    """

    id: int = Field(..., alias="object_attributes.id")
    iid: int = Field(..., alias="object_attributes.iid")
    name: int = Field(..., alias="object_attributes.name")
    branch: str = Field(..., alias="object_attributes.ref")
    sha: str = Field(..., alias="object_attributes.sha")
    source: str = Field(..., alias="object_attributes.source")
    status: str = Field(..., alias="object_attributes.status")
    stages: List[str] = Field(..., alias="object_attributes.stages")
    created_at: str = Field(..., alias="object_attributes.created_at")
    finished_at: Optional[str] = Field(None, alias="object_attributes.finished_at")
    duration: Optional[str] = Field(None, alias="object_attributes.duration")
    variables: List[dict] = Field([], alias="object_attributes.variables")
    builds: List[Job] = Field(...)
    user: User = Field(...)
    project: Project = Field(...)
    commit: Commit = Field(...)
    runner: Optional[Runner] = Field(None)

    def save(self) -> bool:
        """Saves the pipeline on storage"""
        storage = provider.new_instance()
        return storage.store(pipeline=self.json())

    def toJSON(self):
        return json.dumps(self, default=lambda o: o.__dict__, indent=4)
