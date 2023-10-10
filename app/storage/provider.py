"""Storage provider module."""

from app import storage
from app.core.config import settings


def new_instance():
    """Create a new storage instance based on env. variable storage class."""
    class_ = getattr(storage, settings.STORAGE)
    instance = class_()
    return instance
