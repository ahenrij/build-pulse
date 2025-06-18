"""E2E test cases for jobs."""

from fastapi import status
from tests.mocks.mock_job import setup_mock_jobs
from app.core.config import settings

JOB_API_ENDPOINT = "api/v1/job/"

# region List Jobs


def test_get_jobs_ok(client, mock_db_session, mocker, fake_jobs):
    """Test getting jobs filtered by project_id."""
    setup_mock_jobs(mock_db_session, mocker, fake_jobs)
    payload = {"project_id": "250833"}

    response = client.get(JOB_API_ENDPOINT, params=payload)
    assert response.status_code == status.HTTP_200_OK

    jobs = response.json()
    assert len(jobs) == len(fake_jobs), f"Expected 2 job, got {len(jobs)}"

    job = jobs[0]
    assert job["id"] == fake_jobs[0]["id"]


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


# endregion

# region Create Job


def test_create_job_ok(client, job_to_insert, mocker, fake_jobs, mock_db_session):
    """Test integrate job"""
    setup_mock_jobs(mock_db_session, mocker, fake_jobs)

    headers = {"x-gitlab-token": settings.X_GITLAB_TOKEN}
    response = client.post(
        JOB_API_ENDPOINT + "integrate", headers=headers, json=job_to_insert
    )
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == {"message": "Data integrated"}


def test_create_job_bad_token(client, job_to_insert):
    """Test integrate job with a bad Gitlab Token"""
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


# endregion
