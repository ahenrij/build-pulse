"""Configuration file for testing"""

import io
import json
import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.api.dependencies import get_db
import importlib

job_mod = importlib.import_module("app.services.job")


@pytest.fixture
def mock_db_session(mocker):
    """Create mocked session"""
    return mocker.MagicMock()


@pytest.fixture
def client(mocker, mock_db_session):
    """Create mocked client"""
    fake_cm = _FakeSessionMaker(mock_db_session)
    mocker.patch.object(job_mod, "SessionLocal", fake_cm)

    def override_get_db():
        yield mock_db_session

    app.dependency_overrides[get_db] = override_get_db
    yield TestClient(app)
    app.dependency_overrides.clear()


# region mock data


@pytest.fixture
def fake_jobs(shared_datadir):
    """Get jobs mocked data"""
    file = shared_datadir / "jobs.json"
    return json.loads(file.read_text())


@pytest.fixture
def fake_projects(shared_datadir):
    """Get projects mocked data"""
    file = shared_datadir / "projects.json"
    return json.loads(file.read_text())


@pytest.fixture
def job_to_insert(shared_datadir):
    """Get job to insert mocked data"""
    file = shared_datadir / "jobs.json"
    return json.loads(file.read_text())[0]


@pytest.fixture
def fake_ai_models(shared_datadir):
    """Get ai models mocked data"""
    file = shared_datadir / "ai_models.json"
    return json.loads(file.read_text())


@pytest.fixture
def existing_versions(shared_datadir):
    """Get ai model existing versions"""
    file = shared_datadir / "ai_models.json"
    ai_models = json.loads(file.read_text())
    return [(item["version"],) for item in ai_models]


@pytest.fixture
def fake_ai_model_to_create(shared_datadir):
    """Get ai model to insert mocked data"""
    file = shared_datadir / "ai_model_to_create.json"
    return json.loads(file.read_text())


@pytest.fixture()
def model_file():
    """Fichier binaire fictif pour upload."""
    return ("model.pkl", io.BytesIO(b"dummy model bytes"), "application/octet-stream")


@pytest.fixture
def fake_agent_traces(shared_datadir):
    """Get agent traces mocked data"""
    file = shared_datadir / "agent_traces.json"
    return json.loads(file.read_text())


@pytest.fixture
def agent_trace_to_insert(shared_datadir):
    """Get agent trace to insert mocked data"""
    file = shared_datadir / "agent_traces.json"
    return json.loads(file.read_text())[0]


# endregion


class _FakeSessionMaker:
    def __init__(self, db):
        self._db = db

    def __call__(self, *args, **kwargs):
        return self

    def __enter__(self):
        return self._db

    def __exit__(self, exc_type, exc_val, exc_tb):
        pass
