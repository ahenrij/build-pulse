import json

from dependencies import X_GITLAB_TOKEN
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)

dummy_data = {
  "object_attributes": {
    "id": 0,
    "iid": 0,
    "sha": "string",
    "source": "string",
    "status": "string",
    "stages": [
      "string"
    ],
    "created_at": "string",
    "finished_at": "string",
    "duration": "string"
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
      "logs": "string"
    }
  ],
  "project": {
    "id": 0,
    "web_url": "string"
  }
}

def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Pipeline data extraction API"}

def test_no_token_webhook():
    response = client.post("pipelines/data-extraction", data=dummy_data)
    assert response.status_code == 422

def test_wrong_token_webhook():
    data = json.dumps(dummy_data, indent = 4)
    response = client.post("pipelines/data-extraction", headers={"x-gitlab-token": "wrong-gitlab-token"}, data=data)
    assert response.status_code == 400

def test_no_data_webhook():
  header = {"x-gitlab-token": X_GITLAB_TOKEN}
  response = client.post("pipelines/data-extraction", headers=header)
  assert response.status_code == 422

def test_webhook():
    data = json.dumps(dummy_data, indent = 4)
    header = {"x-gitlab-token": X_GITLAB_TOKEN}
    response = client.post("pipelines/data-extraction", headers=header, data=data)
    assert response.status_code == 200