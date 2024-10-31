"""FastApi JSON Response"""

from fastapi import status
from fastapi.responses import JSONResponse


def success(message: str):
    """Success JSON Response."""
    return JSONResponse(content={"message": message})


def server_error(message: str):
    """500 Server Error JSON Response."""
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, content={"message": message}
    )


def too_early(message: str):
    """425 Too Early JSON Response."""
    return JSONResponse(
        status_code=status.HTTP_425_TOO_EARLY, content={"message": message}
    )
