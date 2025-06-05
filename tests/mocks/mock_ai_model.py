from unittest.mock import MagicMock

def get_fake_ai_model():
    return [
        {
        "id": 123456789,
        "project_id": 250833,
        "version": "1.0.1",
        "description": "Test"
        },
        {
        "id": 61163,
        "project_id": 250833,
        "version": "1.0.2",
        "description": "Test2"
        },
    ]

def setup_mock_ai_create(session):
    fake_versions = [("1.0.0",), ("1.0.1",), ("1.0.2",)]

    mock_query = MagicMock()

    session.query.return_value.filter.return_value.all.return_value = fake_versions

    # create
    session.add = mock_query
    session.commit = mock_query
    session.refresh = mock_query  

def setup_mock_ai_models(session):
    
    fake_ai_models = get_fake_ai_model()

    # filter_ai_models query
    session.execute.return_value.scalars.return_value.all.return_value = fake_ai_models

   

