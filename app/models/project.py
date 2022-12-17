from pydantic import BaseModel


class Project(BaseModel):
    id: int
    name: str
    web_url: str

"""
"project": {
    "id": 39737093,
    "name": "Pipeline data extraction",
    "description": null,
    "web_url": "https://gitlab.com/baptiste-mouton/pipeline-data-extraction",
    "avatar_url": null,
    "git_ssh_url": "git@gitlab.com:baptiste-mouton/pipeline-data-extraction.git",
    "git_http_url": "https://gitlab.com/baptiste-mouton/pipeline-data-extraction.git",
    "namespace": "baptiste-mouton",
    "visibility_level": 0,
    "path_with_namespace": "baptiste-mouton/pipeline-data-extraction",
    "default_branch": "main",
    "ci_config_path": ""
  }
"""