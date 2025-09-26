"""Mocks for testing agent traces"""


def setup_mock_agent_traces(session, mocker, fake_agent_traces):
    """Set up mocks for testing agent traces"""
    mock_query = mocker.MagicMock()

    # filter_agent_traces query
    session.execute.return_value.scalars.return_value.all.return_value = (
        fake_agent_traces
    )

    # create
    session.add = mock_query
    session.commit = mock_query
    session.refresh = mock_query
