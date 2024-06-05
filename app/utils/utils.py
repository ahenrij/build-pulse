"""Utilities module."""

import os
import json
from typing import Optional


def read_json_file(filepath: str) -> Optional[list[dict]]:
    """Read a JSON file to a List of dictionnaries."""
    data: Optional[list[dict]] = None
    if os.path.isfile(filepath):
        with open(filepath, mode="r", encoding="utf-8") as f:
            data = json.load(f)
    return data


def read_file(filepath: str) -> Optional[str]:
    """Read textual file."""
    content: Optional[str] = None
    if os.path.isfile(filepath):
        with open(filepath, mode="r", encoding="utf-8") as f:
            content = f.read()
    return content
