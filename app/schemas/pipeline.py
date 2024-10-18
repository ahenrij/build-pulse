"""Pipeline data model sent on status changes.

https://docs.gitlab.com/ee/user/project/integrations/webhook_events.html#pipeline-events
"""

import json
from typing import List, Optional
from pydantic import BaseModel, Field

from .commit import Commit
from .job import Job
from .project import Project
from .user import User
from .runner import Runner


class Pipeline(BaseModel):
    """Model for pipeline data.

    https://docs.gitlab.com/ee/api/pipelines.html
    """

    id: int = Field(..., validation_alias="object_attributes.id")
    iid: int = Field(..., validation_alias="object_attributes.iid")
    name: int = Field(..., validation_alias="object_attributes.name")
    branch: str = Field(..., validation_alias="object_attributes.ref")
    sha: str = Field(..., validation_alias="object_attributes.sha")
    source: str = Field(..., validation_alias="object_attributes.source")
    status: str = Field(..., validation_alias="object_attributes.status")
    stages: List[str] = Field(..., validation_alias="object_attributes.stages")
    created_at: str = Field(..., validation_alias="object_attributes.created_at")
    finished_at: Optional[str] = Field(
        None, validation_alias="object_attributes.finished_at"
    )
    duration: Optional[str] = Field(None, validation_alias="object_attributes.duration")
    variables: List[dict] = Field([], validation_alias="object_attributes.variables")
    builds: List[Job] = Field(...)
    user: User = Field(...)
    project: Project = Field(...)
    commit: Commit = Field(...)
    runner: Optional[Runner] = Field(None)

    def toJSON(self):
        """Convert object to JSON."""
        return json.dumps(self, default=lambda o: o.__dict__, indent=4)
