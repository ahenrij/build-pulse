"""Base Schema."""

from datetime import datetime
from dateutil import parser
from typing import Annotated, Any
from pydantic import BaseModel, BeforeValidator, field_validator


def parse_datetime(value: str):
    """Parse string datetime"""
    if not isinstance(value, str):
        return value
    if value.strip():
        try:
            return parser.isoparse(value[:-4] if value.endswith(" UTC") else value)
        except Exception as e:
            raise ValueError(str(e))  # noqa
    else:
        return None


date_time = Annotated[datetime | None, BeforeValidator(parse_datetime)]


class BaseSchema(BaseModel):
    """Base Schema Class."""

    @field_validator("*")
    @classmethod
    def clean_string(cls, v: Any) -> Any:
        """Clean string fields from null character."""
        if isinstance(v, str):
            return v.replace("\x00", "\uFFFD")
        return v
