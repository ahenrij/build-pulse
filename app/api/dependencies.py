"""Middlewares module."""

from fastapi import Header, HTTPException

from app.core.config import settings


def token(x_gitlab_token: str = Header()):
    """Middleware that ensures that the requests headers bear the appropriate token"""
    if x_gitlab_token != settings.X_GITLAB_TOKEN:
        raise HTTPException(status_code=400, detail="Token header invalid")
