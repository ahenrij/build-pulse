"""Middlewares module."""

import requests
from fastapi import Header, HTTPException

from app.core.config import settings


def token(x_gitlab_token: str = Header()):
    """Middleware that ensures that the requests headers bear the appropriate token"""
    if x_gitlab_token != settings.X_GITLAB_TOKEN:
        raise HTTPException(status_code=400, detail="Token header invalid")


def set_headers():
    """Middleware that sets appropriate headers."""
    return {"PRIVATE-TOKEN": settings.GITLAB_PAT}


## Utility functions
def check_endpoint(endpoint: str):
    """Checks if the specified endpoint is up and running"""
    resp = requests.get(endpoint, headers=set_headers())
    return resp.status_code == 200
