"""ModelType Enum module."""

from enum import Enum


class ModelTypeEnum(str, Enum):
    """Enum for model type."""

    FLAKINESS_DETECTION = "FLAKINESS_DETECTION"
    FLAKINESS_DIAGNOSIS = "FLAKINESS_DIAGNOSIS"
