"""E2E test cases for projects."""
from fastapi import status
from tests.mocks.mock_project import setup_mock_projects

PROJECT_API_ENDPOINT = "api/v1/project/"


def test_get_projects_ok(client, mock_db_session, fake_projects):
    """Test getting project list"""
    setup_mock_projects(mock_db_session, fake_projects)

    response = client.get(PROJECT_API_ENDPOINT)

    assert response.status_code == status.HTTP_200_OK

    project = response.json()
    assert len(project) == 3
    assert project[0]["id"] == 100001
