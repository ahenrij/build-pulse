"""E2E test cases for ai model."""


import io
from fastapi import status
from tests.mocks.mock_ai_model import (
    setup_mock_ai_create,
    setup_mock_ai_models,
    setup_mock_get_model_file,
)

AI_MODEL_API_ENDPOINT = "api/v1/ai-model/"

MOCK_DATA = {
    "project_id": "250833",
    "version": "1.0.3",
    "description": "description",
}


def test_get_ai_models(client, mock_db_session):
    """Test getting ai model list"""
    setup_mock_ai_models(mock_db_session)

    response = client.get(AI_MODEL_API_ENDPOINT)

    assert response.status_code == status.HTTP_200_OK

    ai_model = response.json()
    assert len(ai_model) == 2
    assert ai_model[0]["project_id"] == 250833


def test_create_ai_model_version_already_exists(client, mock_db_session):
    """Test creating ai model with an existing version"""
    setup_mock_ai_create(mock_db_session)

    fake_model_file = io.BytesIO(b"contenu du fichier model.pkl")
    existing_version = "1.0.2"
    data = {**MOCK_DATA, "version": existing_version}

    files = {
        "model": ("model.pkl", fake_model_file, "application/octet-stream"),
    }

    response = client.post(AI_MODEL_API_ENDPOINT, data=data, files=files)

    assert response.status_code == status.HTTP_409_CONFLICT

    error = response.json()
    assert error == {"message": f"Version {existing_version} already exists"}


def test_create_ai_model_no_file(client, mock_db_session):
    """Test creating ai model without file"""
    setup_mock_ai_create(mock_db_session)

    data = MOCK_DATA

    response = client.post(AI_MODEL_API_ENDPOINT, data=data)

    error = response.json()
    e = error["detail"][0]

    assert e["loc"] == ["body", "model"]
    assert e["type"] == "missing"
    assert "field required" == e["msg"].lower()

    assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY


def test_create_ai_model(client, mock_db_session):
    """Test creating an ai model"""
    setup_mock_ai_create(mock_db_session)

    fake_model_file = io.BytesIO(b"contenu du fichier model.pkl")

    data = MOCK_DATA

    files = {
        "model": ("model.pkl", fake_model_file, "application/octet-stream"),
    }

    response = client.post(AI_MODEL_API_ENDPOINT, data=data, files=files)

    assert response.status_code == status.HTTP_200_OK

    success = response.json()
    assert success == {"message": "Model created with id 1"}


def test_get_ai_model_file(client, mock_db_session):
    """Test getting an ai model file"""
    setup_mock_get_model_file(mock_db_session)

    params = {"project_id": "250833"}

    response = client.get(AI_MODEL_API_ENDPOINT + "file", params=params)
    assert response.status_code == status.HTTP_200_OK
    assert response.content == b"contenu du fichier model.pkl"
    assert (
        response.headers["content-disposition"]
        == 'attachment; filename="model_250833_1.0.0.pkl"'
    )


def test_get_ai_model_file_bad_params(client, mock_db_session):
    """Test getting an ai model file with bad parameters"""
    setup_mock_get_model_file(mock_db_session)

    params = {"bad_param": "bad_param"}

    response = client.get(AI_MODEL_API_ENDPOINT + "file", params=params)

    error = response.json()
    e = error["detail"][0]

    assert e["loc"] == ["query", "project_id"]
    assert e["type"] == "missing"
    assert "field required" == e["msg"].lower()
    assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY


def test_get_ai_model_no_file(client, mock_db_session):
    """Test getting an unexistant ai model file"""
    setup_mock_get_model_file(mock_db_session, False)

    params = {"project_id": "250833"}

    response = client.get(AI_MODEL_API_ENDPOINT + "file", params=params)

    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.json()["message"] == (
        f"AI Model for project id {params['project_id']} not found"
    )
