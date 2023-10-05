"""Abstact storage for build data."""

from abc import ABC


class AbstractStorage(ABC):
    """Abstract Storage Class."""

    def store(self, pipeline: any, id: str) -> bool:
        """Store pipeline data."""
        raise NotImplementedError("This method should be override in concrete class.")

    def load(self, id: str):
        """Load saved pipeline data."""
        raise NotImplementedError("This method should be override in concrete class.")

    def delete(self, id: str) -> bool:
        """Delete saved pipeline."""
        raise NotImplementedError("This method should be override in concrete class.")
