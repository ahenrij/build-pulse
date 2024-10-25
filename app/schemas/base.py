"""Base Schema."""

from datetime import datetime
from dateutil import parser
from typing import Annotated, Optional
from pydantic import BeforeValidator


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


def clean_string(value: Optional[str]):
    """Clean string fields from null character."""
    if value is not None:
        return value.replace("\x00", "\uFFFD")
    return value


date_time = Annotated[datetime | None, BeforeValidator(parse_datetime)]

string = Annotated[str | None, BeforeValidator(clean_string)]
