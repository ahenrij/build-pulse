import json
from typing import Optional
from pydantic import BaseModel

from app.storage import provider
from .commit import Commit
from .job import Job
from .project import Project


class PipelineInformation(BaseModel):
    """Model that represents the data that we want to persist from a pipeline"""

    id: int
    iid: int
    sha: str
    source: str
    status: str
    stages: list[str]
    created_at: Optional[str] = None
    finished_at: Optional[str] = None
    duration: Optional[str] = None


class Pipeline(BaseModel):
    object_attributes: PipelineInformation
    builds: list[Job]
    project: Project
    commit: Optional[Commit]

    def save(self) -> bool:
        """Saves the pipeline on storage"""
        storage = provider.new_instance()
        return storage.store(pipeline=self.json())

    def toJSON(self):
        return json.dumps(self, default=lambda o: o.__dict__, indent=4)
