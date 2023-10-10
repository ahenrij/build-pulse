"""Main FastAPI entry point."""

import uvicorn
from fastapi import FastAPI
from app.api.v1.main import api_router
from app.core.config import settings


app = FastAPI(
    title=settings.PROJECT_NAME,
    openapi_url=f"{settings.API_V1_STR}/openapi.json",
)
app.include_router(api_router, prefix=settings.API_V1_STR)


@app.get("/")
def home():
    return "Running..."


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
