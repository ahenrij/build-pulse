"""Simple test cases for the webhook."""

import json
from fastapi import status
from fastapi.testclient import TestClient

from app.main import app
from app.core.config import settings

client = TestClient(app)

REVERSE_API_ENDPOINT = "api/v1/job/integrate"


def load_data() -> dict:
    """Returns Job data for tests."""
    return {
        "object_attributes": {
            "id": 0,
            "iid": 0,
            "sha": "string",
            "source": "string",
            "status": "string",
            "stages": ["string"],
            "created_at": "string",
            "finished_at": "string",
            "duration": "string",
        },
        "builds": [
            {
                "id": 0,
                "stage": "string",
                "name": "string",
                "status": "string",
                "created_at": "string",
                "finished_at": "string",
                "duration": 0,
                "queued_duration": 0,
                "failure_reason": "string",
                "logs": "string",
            }
        ],
        "project": {"id": 0, "web_url": "string"},
    }


def test_home():
    """Test API is up."""
    response = client.get("/")
    assert response.status_code == status.HTTP_200_OK


def test_no_token_webhook():
    """Test reverse API error on no token provided."""
    job = load_data()
    response = client.post(REVERSE_API_ENDPOINT, data=job)
    assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY


def test_invalid_token_webhook():
    """Test reverse API error on invalid token"""
    job = load_data()
    data = json.dumps(job, indent=4)
    response = client.post(
        REVERSE_API_ENDPOINT,
        headers={"x-gitlab-token": "invalid-gitlab-token"},
        content=data,
    )
    assert response.status_code == status.HTTP_400_BAD_REQUEST


def test_no_data_webhook():
    """Test reverse API do not integrate empty data."""
    header = {"x-gitlab-token": settings.X_GITLAB_TOKEN}
    response = client.post(REVERSE_API_ENDPOINT, headers=header)
    assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY
