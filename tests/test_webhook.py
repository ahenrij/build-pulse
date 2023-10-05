"""Simple test cases for the webhook."""

import json
from fastapi.testclient import TestClient

from app.main import app
from app.core.config import settings

client = TestClient(app)

dummy_data = {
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

url = "api/v1/pipeline/webhook"


def test_home():
    response = client.get("/")
    assert response.status_code == 200


def test_no_token_webhook():
    response = client.post(url, data=dummy_data)
    assert response.status_code == 422


def test_wrong_token_webhook():
    data = json.dumps(dummy_data, indent=4)
    response = client.post(
        url,
        headers={"x-gitlab-token": "wrong-gitlab-token"},
        data=data,
    )
    assert response.status_code == 400


def test_no_data_webhook():
    header = {"x-gitlab-token": settings.X_GITLAB_TOKEN}
    response = client.post(url, headers=header)
    assert response.status_code == 422
