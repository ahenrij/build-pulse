"""Agent Trace Data Access Object."""

import logging

from app.dao.base import BaseDAO
from app.filters.agent_trace_filter import AgentTraceFilter
from app.models import AgentTrace
from app.schemas import AgentTraceCreate, AgentTraceUpdate
from sqlalchemy.orm import Session
from typing import List


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class AgentTraceDAO(BaseDAO[AgentTrace, AgentTraceCreate, AgentTraceUpdate]):
    """Agent Trace DAO."""

    async def filter_agent_traces(
        self, db: Session, filter: AgentTraceFilter
    ) -> List[AgentTrace]:
        """Query agent traces using filter."""
        query = filter.filter(db.query(self.model))
        query = filter.sort(query)
        return db.execute(query).scalars().all()


agent_trace = AgentTraceDAO(AgentTrace, AgentTraceCreate)
