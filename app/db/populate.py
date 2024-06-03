"""Populate module."""

import logging


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def populate(completed: bool):
    """Populate database using data folder.

    Params
    ------
        completed (bool): data collection result.
    """
    if not completed:
        logger.warning("Data collection did complete successfully")
        return
    logger.info("Starting database updates...")
