"""Base Schema."""

from datetime import datetime

from typing import Annotated
from pydantic import BeforeValidator

from app.utils.utils import clean_string, parse_datetime


date_time = Annotated[datetime | None, BeforeValidator(parse_datetime)]

string = Annotated[str | None, BeforeValidator(clean_string)]
