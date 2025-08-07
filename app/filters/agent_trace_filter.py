"""Agent Trace Filter."""

from typing import Optional
from fastapi_filter.contrib.sqlalchemy import Filter
from pydantic import field_validator

from app.models.agent_trace import AgentTrace


class AgentTraceFilter(Filter):
    """Agent Trace Filter Class."""

    id: Optional[int] = None
    id__in: Optional[list[int]] = None
    job_id: Optional[int] = None
    execution_time_ms: Optional[int] = None
    order_by: Optional[list[str]] = ["+id"]

    class Constants(Filter.Constants):
        """Filter Constants."""

        model = AgentTrace
        search_field_name = "search"
        search_model_fields = ["prompt", "output"]

    @field_validator("order_by")
    def restrict_sortable_fields(cls, value):
        """Check sortable fields."""
        if value is None:
            return None

        allowed_field_names = ["id", "execution_time_ms", "job_id"]
        for field_name in value:
            field_name = field_name.replace("+", "").replace("-", "")
            if field_name not in allowed_field_names:
                raise ValueError(
                    f"Sorting is available only for fields: {', '.join(allowed_field_names)}"
                )
        return value
