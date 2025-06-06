"""E2E test cases for jobs."""

from fastapi import status
from tests.mocks.mock_job import setup_mock_jobs
from app.core.config import settings

JOB_API_ENDPOINT = "api/v1/job/"


def test_get_jobs(client, mock_db_session):
    """Test getting jobs filtered by project_id."""
    setup_mock_jobs(mock_db_session)
    payload = {"project_id": "250833"}

    response = client.get(JOB_API_ENDPOINT, params=payload)
    assert response.status_code == status.HTTP_200_OK

    jobs = response.json()
    assert len(jobs) == 2, f"Expected 2 job, got {len(jobs)}"

    job = jobs[0]
    assert job["id"] == 123456789


def test_get_jobs_bad_entity(client):
    """Test getting jobs with bad payload."""
    bad_payload = {"bad_field": "test"}

    response = client.get(JOB_API_ENDPOINT, params=bad_payload)
    assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY
    error = response.json()
    e = error["detail"][0]

    assert e["loc"] == ["query", "project_id"]
    assert e["type"] == "missing"
    assert "field required" == e["msg"].lower()


def test_create_job(client, mock_db_session):
    """Test integrate job"""
    setup_mock_jobs(mock_db_session)

    job_to_insert = {
        "id": 10043658706,
        "stage": "test",
        "name": "unit_tests",
        "status": "failed",
        "branch": "feature/new-api-endpoint",
        "created_at": "2025-06-03T10:15:00Z",
        "started_at": "2025-06-03T10:16:00Z",
        "finished_at": "2025-06-03T10:25:00Z",
        "duration": 540.0,
        "queued_duration": 60.0,
        "failure_reason": "Test suite failed",
        "allow_failure": False,
        "logs": "Traceback (most recent call last): ...",
        "user": {
            "id": 42,
            "username": "jdoe",
            "name": "John Doe",
            "email": "jdoe@example.com",
        },
        "commit": {
            "id": "abcdef1234567890",
            "message": "Test the CI integration.",
            "short_id": "0ff3ae19",
            "title": "Test the CI integration.",
            "created_at": "2015-12-24T16:51:14.000+01:00",
            "author_email": "admin@example.com",
            "author_name": "Administrator",
        },
        "runner": {
            "id": 12,
            "description": "GitLab Runner on AWS EC2",
            "active": True,
            "runner_type": "instance",
            "is_shared": False,
            "ip_address": "eee",
        },
        "environment": "staging",
        "pipeline_id": 987654321,
        "project_id": 250833,
    }
    headers = {"x-gitlab-token": settings.X_GITLAB_TOKEN}
    response = client.post(
        JOB_API_ENDPOINT + "integrate", headers=headers, json=job_to_insert
    )
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == {"message": "Data integrated"}


def test_create_job_bad_token(client):
    """Test integrate job with a bad Gitlab Token"""
    job_to_insert = {
        "id": 123456789,
        "stage": "test",
        "name": "unit_tests",
        "status": "failed",
        "branch": "feature/new-api-endpoint",
        "created_at": "2025-06-03T10:15:00Z",
        "started_at": "2025-06-03T10:16:00Z",
        "finished_at": "2025-06-03T10:25:00Z",
        "duration": 540.0,
        "queued_duration": 60.0,
        "failure_reason": "Test suite failed",
        "allow_failure": False,
        "logs": "Traceback (most recent call last): ...",
        "user": {
            "id": 42,
            "username": "jdoe",
            "name": "John Doe",
            "email": "jdoe@example.com",
        },
        "commit": {
            "id": "abcdef1234567890",
            "message": "Test the CI integration.",
            "short_id": "0ff3ae19",
            "title": "Test the CI integration.",
            "created_at": "2015-12-24T16:51:14.000+01:00",
            "author_email": "admin@example.com",
            "author_name": "Administrator",
        },
        "runner": {
            "id": 12,
            "description": "GitLab Runner on AWS EC2",
            "active": True,
            "runner_type": "instance",
            "is_shared": False,
            "ip_address": "eee",
        },
        "environment": "staging",
        "pipeline_id": 987654321,
        "project_id": 250833,
    }
    headers = {"x-gitlab-token": "bad-token"}
    response = client.post(
        JOB_API_ENDPOINT + "integrate", headers=headers, json=job_to_insert
    )

    assert response.json()["detail"] == "Token header invalid"
    assert response.status_code == status.HTTP_400_BAD_REQUEST


def test_create_job_bad_entity(client):
    """Test integrate job with a bad model"""
    bad_payload = {"bad_field": "bad-field"}

    response = client.post(JOB_API_ENDPOINT + "integrate", params=bad_payload)
    assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

    error = response.json()
    e = error["detail"][0]

    assert e["loc"] == ["header", "x-gitlab-token"]
    assert e["type"] == "missing"
    assert "field required" == e["msg"].lower()

