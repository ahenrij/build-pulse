"""AI Model Filter."""

from typing import Optional
from fastapi_filter.contrib.sqlalchemy import Filter
from pydantic import field_validator

from app.models.ai_model import AIModel
from app.enums import ModelTypeEnum


class AIModelFilter(Filter):
    """AI Model Filter Class."""

    id: Optional[int] = None
    id__in: Optional[list[int]] = None
    project_id: Optional[int] = None
    version: Optional[str] = None
    model_type: Optional[ModelTypeEnum] = None
    order_by: Optional[list[str]] = ["+id"]

    class Constants(Filter.Constants):
        """Filter Constants."""

        model = AIModel
        search_field_name = "search"
        search_model_fields = ["description"]

    @field_validator("order_by")
    def restrict_sortable_fields(cls, value):
        """Check sortable fields."""
        if value is None:
            return None

        allowed_field_names = ["id", "version"]
        for field_name in value:
            field_name = field_name.replace("+", "").replace("-", "")  #
            if field_name not in allowed_field_names:
                raise ValueError(
                    f"Sorting is available only for fields: {', '.join(allowed_field_names)}"
                )
        return value
