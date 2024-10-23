"""Main FastAPI entry point."""

import logging
import uvicorn
from fastapi import FastAPI
from contextlib import asynccontextmanager

from app.api.v1.main import api_router
from app.core.config import settings
from app import services


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):  # noqa
    """Start the historical data collection."""
    # Data integration
    services.job.collect_and_integrate()
    # After app startup
    yield


app = FastAPI(
    title=settings.PROJECT_NAME,
    openapi_url=f"{settings.API_V1_STR}/openapi.json",
    lifespan=lifespan,
)
app.include_router(api_router, prefix=settings.API_V1_STR)


@app.get("/")
def home():
    """API Welcome"""
    return "Running..."


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
