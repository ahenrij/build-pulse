"""Utilities module."""

import os
import simplejson
from typing import Optional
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
