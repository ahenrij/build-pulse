from pydantic import BaseModel


class Project(BaseModel):
    id: int
    name: str
    web_url: str
    default_branch: str
    