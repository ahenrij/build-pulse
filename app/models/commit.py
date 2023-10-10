from typing import Optional
from pydantic import BaseModel


class CommitAuthor(BaseModel):
    name: str
    email: str


class Commit(BaseModel):
    id: str
    message: Optional[str]
    title: Optional[str]
    timestamp: str
    url: str
    author: CommitAuthor
