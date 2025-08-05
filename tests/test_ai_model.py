"""E2E test cases for ai model."""

import pytest
from fastapi import status
from pytest_lazyfixture import lazy_fixture
from tests.mocks.mock_ai_model import (
    setup_mock_ai_models,
    setup_mock_get_model_file,
)


AI_MODEL_API = "api/v1/ai-model/"


# region List models


def test_get_ai_models(client, mock_db_session, fake_ai_models, mocker):
    """Test getting ai model list"""
    setup_mock_ai_models(mock_db_session, fake_ai_models, mocker)

    resp = client.get(AI_MODEL_API)
    assert resp.status_code == status.HTTP_200_OK

    body = resp.json()
    assert len(body) == len(fake_ai_models)
    assert body[0]["project_id"] == fake_ai_models[0]["project_id"]


# endregion

# region Create model


def test_create_ai_model_version_exists(  # pylint: disable=too-many-positional-arguments
    client,
    mock_db_session,
    existing_versions,
    mocker,
    model_file,
    fake_ai_model_to_create,
):
    """Test creating ai model with an existing version"""
    setup_mock_ai_models(mock_db_session, existing_versions, mocker)

    data = {
        **fake_ai_model_to_create,
        "version": "1.0.2",
        "model_type": "FLAKINESS_DETECTION",
    }
    files = {"model": model_file}

    resp = client.post(AI_MODEL_API, data=data, files=files)
    assert resp.status_code == status.HTTP_409_CONFLICT
    assert resp.json() == {"message": "Version 1.0.2 already exists"}


@pytest.mark.parametrize(
    "files,missing_field",
    [
        ({}, "model"),
        (
            lazy_fixture("model_file"),
            "version",
        ),
    ],
)
def test_create_ai_model_validation_error(  # pylint: disable=too-many-positional-arguments
    client,
    mock_db_session,
    existing_versions,
    mocker,
    files,
    missing_field,
    fake_ai_model_to_create,
):
    """Test creating ai model without file"""
    setup_mock_ai_models(mock_db_session, existing_versions, mocker)

    data = fake_ai_model_to_create.copy()
    data.pop(missing_field, None)
    _files = {"model": files} if missing_field != "model" else None

    resp = client.post(AI_MODEL_API, data=data, files=_files)
    assert resp.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

    error = resp.json()["detail"][0]
    assert error["loc"][-1] == missing_field
    assert error["type"] == "missing"


def test_create_ai_model_ok(  # pylint: disable=too-many-positional-arguments
    client,
    mock_db_session,
    existing_versions,
    mocker,
    model_file,
    fake_ai_model_to_create,
):
    """Test creating an ai model"""
    setup_mock_ai_models(mock_db_session, existing_versions, mocker)

    resp = client.post(
        AI_MODEL_API, data=fake_ai_model_to_create, files={"model": model_file}
    )
    assert resp.status_code == status.HTTP_200_OK
    assert resp.json() == {"message": "Model created with id 1"}


# endregion

# region Get model file


def test_get_ai_model_file_ok(client, mock_db_session, fake_ai_models):
    """Test getting a binary ai model file"""
    setup_mock_get_model_file(mock_db_session)

    params = {
        "project_id": fake_ai_models[0]["project_id"],
        "model_type": fake_ai_models[0]["model_type"],
    }
    resp = client.get(f"{AI_MODEL_API}file", params=params)

    assert resp.status_code == status.HTTP_200_OK
    assert resp.content == b"contenu du fichier model.pkl"
    assert (
        resp.headers["content-disposition"]
        == 'attachment; filename="model_250833_1.0.0.pkl"'
    )


@pytest.mark.parametrize(
    "params,expected_loc",
    [
        ({"bad_param": "bad_param"}, "project_id"),
        ({}, "project_id"),
    ],
)
def test_get_ai_model_file_bad_params(client, mock_db_session, params, expected_loc):
    """Test getting an ai model file with bad parameters"""
    setup_mock_get_model_file(mock_db_session)

    resp = client.get(f"{AI_MODEL_API}file", params=params)
    assert resp.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

    error = resp.json()["detail"][0]
    assert error["loc"][-1] == expected_loc
    assert error["type"] == "missing"


def test_get_ai_model_file_not_found(client, mock_db_session, fake_ai_models):
    """Test getting an unexistant ai model file"""
    setup_mock_get_model_file(mock_db_session, has_file=False)

    params = {
        "project_id": fake_ai_models[0]["project_id"],
        "model_type": fake_ai_models[0]["model_type"],
    }
    resp = client.get(f"{AI_MODEL_API}file", params=params)

    assert resp.status_code == status.HTTP_404_NOT_FOUND
    assert resp.json() == {
        "message": f"AI Model for project id {params['project_id']} not found"
    }


# endregion
