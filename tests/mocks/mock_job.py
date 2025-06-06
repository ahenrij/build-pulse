"""Mocks for testing jobs"""

from unittest.mock import MagicMock


def get_fake_jobs():
    """Create fake jobs data"""
    return [
        {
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
                "message": "Add new endpoint for user profile",
                "author": "John Doe",
                "author_name": "John Doe",
                "author_email": "jdoe@example.com",
                "timestamp": "2025-06-03T09:45:00Z",
            },
            "runner": {
                "id": 12,
                "description": "GitLab Runner on AWS EC2",
                "active": True,
                "runner_type": "instance",
                "is_shared": False,
            },
            "environment": "staging",
            "pipeline_id": 987654321,
            "project_id": 250833,
            "flaky": True,
            "flaky_reason": "Non-deterministic timeout",
            "flaky_hat": False,
            "manifest": {
                "test_cases": [
                    {"name": "test_login", "status": "passed"},
                    {"name": "test_register", "status": "failed"},
                ],
                "env_vars": {"PYTHON_ENV": "test", "DEBUG": "1"},
            },
        },
        {
            "id": 1685248,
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
                "message": "Add new endpoint for user profile",
                "author": "John Doe",
                "author_name": "John Doe",
                "author_email": "jdoe@example.com",
                "timestamp": "2025-06-03T09:45:00Z",
            },
            "runner": {
                "id": 12,
                "description": "GitLab Runner on AWS EC2",
                "active": True,
                "runner_type": "instance",
                "is_shared": False,
            },
            "environment": "staging",
            "pipeline_id": 687485,
            "project_id": 250833,
            "flaky": True,
            "flaky_reason": "Non-deterministic timeout",
            "flaky_hat": False,
            "manifest": {
                "test_cases": [
                    {"name": "test_login", "status": "passed"},
                    {"name": "test_register", "status": "failed"},
                ],
                "env_vars": {"PYTHON_ENV": "test", "DEBUG": "1"},
            },
        },
    ]


def setup_mock_jobs(session):
    """Set up mocks for testing jobs"""
    fake_jobs = get_fake_jobs()
    mock_query = MagicMock()

    # filter_jobs query
    session.execute.return_value.scalars.return_value.all.return_value = fake_jobs

    # create
    session.add = mock_query
    session.commit = mock_query
    session.refresh = mock_query
