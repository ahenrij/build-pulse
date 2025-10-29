"""Main FastAPI entry point."""

import logging
import threading
import uvicorn
from fastapi import FastAPI
from contextlib import asynccontextmanager
from apscheduler.schedulers.background import BackgroundScheduler

from app.api.v1.main import api_router
from app.core.config import settings
from app import services


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def configure_scheduler(app: FastAPI):
    """Configure the background scheduler."""
    app.scheduler = BackgroundScheduler()
    app.scheduler.add_job(
        services.job.collect_and_integrate,
        "interval",
        seconds=settings.DATA_REFRESH_INTERVAL,
    )
    app.scheduler.start()


def background_tasks():
    """Launch background tasks on startup."""
    services.project.update_projects()
    # services.job.update_logs()
    services.job.collect_and_integrate()


@asynccontextmanager
async def lifespan(app: FastAPI):  # noqa
    """API lifespan."""
    # on app startup
    threading.Thread(target=background_tasks, daemon=True).start()

    app.scheduler = None
    if settings.DATA_REFRESH_INTERVAL:
        configure_scheduler(app)

    yield
    # on app shutdown
    if app.scheduler:
        app.scheduler.shutdown()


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
