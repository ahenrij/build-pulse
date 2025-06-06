"""Mocks for testing ai models"""

import io
from unittest.mock import MagicMock

from app.models import AIModel


def get_fake_ai_model():
    """Create fake ai models"""
    return [
        {
            "id": 123456789,
            "project_id": 250833,
            "version": "1.0.1",
            "description": "Test",
        },
        {"id": 61163, "project_id": 250833, "version": "1.0.2", "description": "Test2"},
    ]


def setup_mock_get_model_file(session, has_file: bool = True):
    """Set up mocks for getting ai models files"""
    fake_model_file = AIModel(
        project_id=1111,
        version="1.0.0",
        description="string",
        model=io.BytesIO(b"contenu du fichier model.pkl").getvalue(),
    )

    session.query.return_value.filter.return_value.order_by.return_value.first.return_value = (
        fake_model_file if has_file else None
    )


def setup_mock_ai_create(session):
    """Set up mocks for create ai models"""
    fake_versions = [("1.0.0",), ("1.0.1",), ("1.0.2",)]

    session.query.return_value.filter.return_value.all.return_value = fake_versions

    def fake_refresh(obj):
        if getattr(obj, "id", None) is None:
            obj.id = 1

    session.add = MagicMock()
    session.commit = MagicMock()
    session.refresh = MagicMock(side_effect=fake_refresh)


def setup_mock_ai_models(session):
    """Set up mocks for getting ai models"""
    fake_ai_models = get_fake_ai_model()

    # filter_ai_models query
    session.execute.return_value.scalars.return_value.all.return_value = fake_ai_models
