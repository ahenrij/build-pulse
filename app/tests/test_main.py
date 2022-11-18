from fastapi.testclient import TestClient
from fastapi import Header

from app.main import app

client = TestClient(app)

def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello World"}

def test_no_token_webhook():
    response = client.get("pipelines/data-extraction")
    assert response.status_code == 405

def test_wrong_token_webhook():
    response = client.get("pipelines/data-extraction", headers={"x_gitlab_token": "wrong-gitlab-token"})
    assert response.status_code == 405