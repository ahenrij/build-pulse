"""Mocks for testing projects"""


def setup_mock_projects(session, fake_projects):
    """Set up mocks for testing projects"""
    # find_all
    session.query.return_value.offset.return_value.limit.return_value.all.return_value = (
        fake_projects
    )
