"""Main FastAPI entry point."""

from contextlib import asynccontextmanager
import uvicorn
import glbuild
from fastapi import FastAPI
from app.api.v1.main import api_router
from app.core.config import settings


@asynccontextmanager
async def lifespan(app: FastAPI):  # noqa
    """Start the historical data collection."""
    # Collect data
    glb = glbuild.GitLabBuild(token=settings.GITLAB_PAT, projects=[1538, 5427])
    glb.start(n=500, output="./data")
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
