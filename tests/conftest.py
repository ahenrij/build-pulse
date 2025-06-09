"""Configuration file for testing"""

import pytest
from fastapi.testclient import TestClient
from unittest.mock import MagicMock
from app.main import app
from app.api.dependencies import get_db
import importlib

job_mod = importlib.import_module("app.services.job")


@pytest.fixture
def mock_db_session():
    """Create mocked session"""
    return MagicMock()


class _FakeSessionMaker:
    def __init__(self, db):
        self._db = db

    # mock when `with SessionLocal()
    def __call__(self, *args, **kwargs):
        return self

    def __enter__(self):
        return self._db

    def __exit__(self, exc_type, exc_val, exc_tb):
        pass


@pytest.fixture
def client(monkeypatch, mock_db_session):
    """Create mocked client"""
    fake_cm = _FakeSessionMaker(mock_db_session)
    monkeypatch.setattr(job_mod, "SessionLocal", fake_cm, raising=True)

    def override_get_db():
        yield mock_db_session

    app.dependency_overrides[get_db] = override_get_db
    yield TestClient(app)
    app.dependency_overrides.clear()
