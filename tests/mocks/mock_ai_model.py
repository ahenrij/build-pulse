"""Mocks for testing ai models"""

import io
from app.models import AIModel


def setup_mock_get_model_file(session, has_file: bool = True):
    """Set up mocks for getting ai models files"""
    fake_model_file = AIModel(
        **{
            "project_id": 1111,
            "version": "1.0.0",
            "description": "string",
            "model": io.BytesIO(b"contenu du fichier model.pkl").getvalue(),
            "model_type": "FLAKINESS_DETECTION",
        }
    )

    session.query.return_value.filter.return_value.filter.return_value.order_by.return_value.first.return_value = (
        fake_model_file if has_file else None
    )


def setup_mock_ai_models(session, return_value, mocker):
    """Set up mocks for getting ai models"""
    # filter_ai_models query
    session.execute.return_value.scalars.return_value.all.return_value = return_value

    session.query.return_value.filter.return_value.filter.return_value.all.return_value = (
        return_value
    )

    def fake_refresh(obj):
        if getattr(obj, "id", None) is None:
            obj.id = 1

    session.add = mocker.MagicMock()
    session.commit = mocker.MagicMock()
    session.refresh = mocker.MagicMock(side_effect=fake_refresh)
