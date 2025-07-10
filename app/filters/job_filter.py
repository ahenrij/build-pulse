"""Job Filter."""

from datetime import datetime
from typing import Optional
from fastapi_filter.contrib.sqlalchemy import Filter
from pydantic import field_validator
from app.enums import FlakyHatEnum
from app.models.job import Job


class JobFilter(Filter):
    """Job Filter Class."""

    id: Optional[int] = None
    id__in: Optional[list[int]] = None
    status: Optional[str] = None
    status__in: Optional[list[str]] = None
    project_id: Optional[int]
    flaky: Optional[bool] = None
    created_at__gte: Optional[datetime] = None
    created_at__lte: Optional[datetime] = None
    order_by: Optional[list[str]] = ["+created_at"]
    flaky_hat: Optional[FlakyHatEnum] = None
    failure_category: Optional[str] = None

    class Constants(Filter.Constants):
        """Filter Constants."""

        model = Job
        search_field_name = "search"
        search_model_fields = ["name", "stage"]

    @field_validator("order_by")
    def restrict_sortable_fields(cls, value):
        """Check sortable fields."""
        if value is None:
            return None

        allowed_field_names = ["created_at", "id"]
        for field_name in value:
            field_name = field_name.replace("+", "").replace("-", "")  #
            if field_name not in allowed_field_names:
                raise ValueError(
                    f"Sorting is available only for fields: {', '.join(allowed_field_names)}"
                )
        return value
