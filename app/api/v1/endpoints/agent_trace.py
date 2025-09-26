"""Pipeline resource endpoints."""

import logging
from typing import List
from fastapi import APIRouter, Depends
from fastapi_filter import FilterDepends
from app.api import dependencies, responses
from app import schemas, dao
from sqlalchemy.orm import Session
from app.filters.agent_trace_filter import AgentTraceFilter

router = APIRouter()


@router.get("/", response_model=List[schemas.AgentTrace])
async def search_agent_traces(
    *,
    agent_trace_filter: AgentTraceFilter = FilterDepends(AgentTraceFilter),
    db: Session = Depends(dependencies.get_db),
):
    """Query agent traces."""
    return await dao.agent_trace.filter_agent_traces(db, filter=agent_trace_filter)


@router.post(
    "/",
)
async def integrate(
    *,
    agent_trace: schemas.AgentTraceCreate,
    db: Session = Depends(dependencies.get_db),
):
    """Integrate a new agent trace."""
    try:
        dao.agent_trace.create(db=db, obj_in=agent_trace)
        return responses.success("Agent trace integrated successfully.")
    except Exception as e:
        logging.error("Error integrating agent trace: %e", e)
        return responses.server_error("Failed to integrate agent trace.")
