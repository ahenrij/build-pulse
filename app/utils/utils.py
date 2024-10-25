"""Utilities module."""

import os
import simplejson
from dateutil import parser
from typing import Any, Optional
from json_repair import repair_json


def read_json_file(filepath: str) -> Optional[list[dict]]:
    """Read a JSON file to a List of dictionnaries."""
    data: Optional[list[dict]] = None
    if os.path.isfile(filepath):
        with open(filepath, mode="r", encoding="utf-8") as f:
            content = f.read()
            data = repair_json(content, return_objects=True)
            data = simplejson.loads(simplejson.dumps(data, ignore_nan=True))
    return data


def read_file(filepath: str) -> Optional[str]:
    """Read textual file."""
    content: Optional[str] = None
    if os.path.isfile(filepath):
        with open(filepath, mode="r", encoding="utf-8") as f:
            content = f.read()
    return content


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


def clean_string(value: Optional[Any]):
    """Clean string fields from null character."""
    if isinstance(value, bytes):
        value = value.decode(encoding="utf-8", errors="replace")
    if isinstance(value, str):
        return value.replace("\x00", "\uFFFD")
    return None
