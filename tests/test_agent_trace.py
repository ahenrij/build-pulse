"""E2E test cases for agent traces."""

from fastapi import status
from tests.mocks.mock_agent_trace import setup_mock_agent_traces

AGENT_TRACE_API_ENDPOINT = "api/v1/agent-trace/"

# region List Agent Traces


def test_get_agent_traces_ok(client, mock_db_session, mocker, fake_agent_traces):
    """Test getting agent traces filtered by job_id."""
    setup_mock_agent_traces(mock_db_session, mocker, fake_agent_traces)
    payload = {"job_id": "5001"}

    response = client.get(AGENT_TRACE_API_ENDPOINT, params=payload)
    assert response.status_code == status.HTTP_200_OK

    agent_traces = response.json()
    assert len(agent_traces) == len(
        fake_agent_traces
    ), f"Expected 2 agent traces, got {len(agent_traces)}"

    agent_trace = agent_traces[0]
    assert agent_trace["prompt"] == fake_agent_traces[0]["prompt"]


def test_get_agent_traces_bad_entity(client):
    """Test getting agent traces with bad payload."""
    bad_payload = {"id": "test"}

    response = client.get(AGENT_TRACE_API_ENDPOINT, params=bad_payload)
    assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY
    error = response.json()
    e = error["detail"][0]

    assert e["loc"] == ["query", "id"]
    assert e["type"] == "int_parsing"


# endregion

# region Create Agent Trace


def test_create_agent_trace_ok(client, agent_trace_to_insert):
    """Test integrate agent trace"""
    response = client.post(AGENT_TRACE_API_ENDPOINT, json=agent_trace_to_insert)
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == {"message": "Agent trace integrated successfully."}


def test_create_agent_trace_bad_entity(client):
    """Test integrate agent trace with a bad model"""
    bad_payload = {"bad_field": "bad-field"}

    response = client.post(AGENT_TRACE_API_ENDPOINT, params=bad_payload)
    assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

    error = response.json()
    e = error["detail"][0]

    assert "field required" == e["msg"].lower()


# endregion
