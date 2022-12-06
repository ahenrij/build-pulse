from typing import Optional

from pydantic import BaseModel


class Job(BaseModel):
    id: int
    stage: str
    name: str
    status: str
    created_at: str
    finished_at: Optional[str] = None
    duration: Optional[int] = None
    queued_duration: Optional[int] = None
    failure_reason: Optional[str] = None
    logs: Optional[str] = None


"""
"id": 379,
"stage": "deploy",
"name": "staging",
"status": "created",
"created_at": "2016-08-12 15:23:28 UTC",
"started_at": null,
"finished_at": null,
"duration": null,
"queued_duration": null,
"failure_reason": null,
"when": "on_success",
"manual": false,
"allow_failure": false,
"user":{
    "id": 1,
    "name": "Administrator",
    "username": "root",
    "avatar_url": "http://www.gravatar.com/avatar/e32bd13e2add097461cb96824b7a829c?s=80\u0026d=identicon",
    "email": "admin@example.com"
},
"runner": null,
"artifacts_file":{
    "filename": null,
    "size": null
},
"environment": {
    "name": "staging",
    "action": "start",
    "deployment_tier": "staging"
}
}
"""