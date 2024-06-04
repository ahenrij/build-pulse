"""Main API v1"""

from fastapi import APIRouter
from app.api.v1.endpoints import job


api_router = APIRouter()

api_router.include_router(job.router, prefix="/job", tags=["jobs"])
