"""Mocks for testing jobs"""


def setup_mock_jobs(session, mocker, fake_jobs):
    """Set up mocks for testing jobs"""
    mock_query = mocker.MagicMock()

    # filter_jobs query
    session.execute.return_value.scalars.return_value.all.return_value = fake_jobs

    # create
    session.add = mock_query
    session.commit = mock_query
    session.refresh = mock_query
