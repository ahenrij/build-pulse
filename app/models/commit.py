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
    
"""
"commit": {
    "id": "c310b862d07119765f6e396618e9821555a2b07e",
    "message": "refactor\n",
    "title": "refactor",
    "timestamp": "2022-12-11T23:41:52-05:00",
    "url": "https://gitlab.com/baptiste-mouton/pipeline-data-extraction/-/commit/c310b862d07119765f6e396618e9821555a2b07e",
    "author": {
      "name": "Baptiste Mouton",
      "email": "baptiste.mouton@etu.umontpellier.fr"
    }
  }
"""