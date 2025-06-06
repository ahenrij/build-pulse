"""Configuration file for testing"""

import pytest
from fastapi.testclient import TestClient
from unittest.mock import MagicMock, patch
from app.main import app
from app.api.dependencies import get_db


@pytest.fixture
def mock_db_session():
    """Create mocked session"""
    return MagicMock()


@pytest.fixture
def client(mock_db_session):
    """Create mocked client"""
    with patch("app.services.job.SessionLocal") as mock_session:
        mock_session.return_value.__enter__.return_value = mock_db_session

        def override_get_db():
            yield mock_db_session

        app.dependency_overrides[get_db] = override_get_db
        yield TestClient(app)
        app.dependency_overrides.clear()
