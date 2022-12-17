import json
from typing import Optional

from models.commit import Commit
from models.job import Job
from models.project import Project
from pydantic import BaseModel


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

    def toJSON(self):
        return json.dumps(self, default=lambda o: o.__dict__, 
            indent=4)

"""
GitLab pipeline webhook body:
{
"id": 31,
"iid": 3,
"ref": "master",
"tag": false,
"sha": "bcbb5ec396a2c0f828686f14fac9b80b780504f2",
"before_sha": "bcbb5ec396a2c0f828686f14fac9b80b780504f2",
"source": "merge_request_event",
"status": "success",
"stages":[
    "build",
    "test",
    "deploy"
],
"created_at": "2016-08-12 15:23:28 UTC",
"finished_at": "2016-08-12 15:26:29 UTC",
"duration": 63,
"variables": [
{
    "key": "NESTOR_PROD_ENVIRONMENT",
    "value": "us-west-1"
}
],
"source_pipeline":{
      "project":{
        "id": 41,
        "web_url": "https://gitlab.example.com/gitlab-org/upstream-project",
        "path_with_namespace": "gitlab-org/upstream-project",
      },
      "pipeline_id": 30,
      "job_id": 3401
   },
}
"""