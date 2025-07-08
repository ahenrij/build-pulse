"""Flaky Hat Enum module."""

from enum import Enum


class FlakyHatEnum(str, Enum):
    """Enum for Flaky Hat statuses."""

    NOT_PREDICTED = "NOT_PREDICTED"
    PREDICTED_FLAKY = "PREDICTED_FLAKY"
    PREDICTED_REGULAR = "PREDICTED_REGULAR"
    UNPREDICTABLE = "UNPREDICTABLE"
