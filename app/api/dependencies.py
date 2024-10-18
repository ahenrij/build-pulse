"""Middlewares module."""

from typing import Generator
from contextlib import contextmanager
from app.db.session import SessionLocal
from fastapi import Header, HTTPException

from app.core.config import settings


def token(x_gitlab_token: str = Header()):
    """Middleware that ensures that the requests headers bear the appropriate token"""
    if x_gitlab_token != settings.X_GITLAB_TOKEN:
        raise HTTPException(status_code=400, detail="Token header invalid")


def get_db() -> Generator:
    """Open db session.

    Yields:
        Generator: database local session
    """
    try:
        db = SessionLocal()
        yield db
    finally:
        db.close()


@contextmanager
def get_context_db():
    """Get db session in context manager."""
    return get_db()
