"""Mocks for testing jobs"""


def setup_mock_jobs(session, mocker, fake_jobs):
    """Set up mocks for testing jobs"""
    mock_query = mocker.MagicMock()

    mocker.patch(
        "app.services.gitlab_api.GitLabApi.get_log_file",
        return_value=fake_jobs[0]["logs"],
    )
    mocker.patch("app.broker.publisher.Publisher.broadcast", return_value=None)

    # filter_jobs query
    session.execute.return_value.scalars.return_value.all.return_value = fake_jobs

    # create
    session.add = mock_query
    session.commit = mock_query
    session.refresh = mock_query
