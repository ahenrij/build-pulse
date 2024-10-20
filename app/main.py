"""Main FastAPI entry point."""

import logging
import uvicorn
import glbuild
from fastapi import FastAPI
from contextlib import asynccontextmanager

from app.db.session import SessionLocal
from app.api.v1.main import api_router
from app.core.config import settings
from app import dao


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):  # noqa
    """Start the historical data collection."""
    # Collect historical data
    # """
    glb = glbuild.GitLabBuild(
        base_url=settings.GITLAB_BASE_URL,
        token=settings.GITLAB_PAT,
        projects=settings.GITLAB_PROJECTS,
    )
    completed = glb.start(
        n=settings.GITLAB_MAX_HISTORICAL_BUILDS, output=settings.DATA_OUTPUT_TMP_DIR
    )
    # """
    if not completed:
        logger.warning("Data collection did not complete successfully")
        return
    with SessionLocal() as db:
        dao.job.bulk_upsert(db)
        dao.job.update_flakiness(db)
    yield
    # After app startup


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
