import io
from fastapi import status
from tests.mocks.mock_ai_model import setup_mock_ai_create, setup_mock_ai_models

AI_MODEL_API_ENDPOINT = "api/v1/ai-model/"

def test_get_ai_models(client,mock_db_session):
    """Test getting ai model list"""

    setup_mock_ai_models(mock_db_session)

    response = client.get(AI_MODEL_API_ENDPOINT)
    
    assert response.status_code == status.HTTP_200_OK
    
    ai_model = response.json()
    assert len(ai_model) == 2
    assert ai_model[0]["project_id"] == 250833

def test_create_ai_model_version_exists(client,mock_db_session):
    """Test creating ai model with an existing version"""

    setup_mock_ai_create(mock_db_session)

    fake_model_file = io.BytesIO(b"contenu du fichier model.pkl")

    data = {
        "project_id": "250833",
        "version": "1.0.2",
        "description": "test3",
    }
    files = {
        "model": ("model.pkl", fake_model_file, "application/octet-stream"),
    }

    response = client.post(AI_MODEL_API_ENDPOINT, data=data, files=files)

    assert response.status_code == status.HTTP_500_INTERNAL_SERVER_ERROR

def test_create_ai_model_no_file(client,mock_db_session):
    """Test creating ai model without file"""

    setup_mock_ai_create(mock_db_session)

    data = {
        "project_id": "250833",
        "version": "1.0.2",
        "description": "test3",
    }
   

    response = client.post(AI_MODEL_API_ENDPOINT, data=data)

    assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

def test_create_ai_model_bad_format(client,mock_db_session):
    """Test creating ai model with a file in an incorrect format"""

    setup_mock_ai_create(mock_db_session)
    data = {
        "project_id": "250833",
        "version": "1.0.2",
        "description": "test3",
    }
    files = {
        "model": ("model.pkl", "bad file", "application/octet-stream"),
    }

    response = client.post(AI_MODEL_API_ENDPOINT, data=data, files=files)

    assert response.status_code == status.HTTP_500_INTERNAL_SERVER_ERROR

def test_create_ai_model(client,mock_db_session):
    """Test creating an ai model"""
    setup_mock_ai_create(mock_db_session)

    fake_model_file = io.BytesIO(b"contenu du fichier model.pkl")

    data = {
        "project_id": "250833",
        "version": "1.0.3",
        "description": "test3",
    }
    files = {
        "model": ("model.pkl", fake_model_file, "application/octet-stream"),
    }

    response = client.post(AI_MODEL_API_ENDPOINT, data=data, files=files)

    assert response.status_code == status.HTTP_200_OK