"""Main API v1"""

from fastapi import APIRouter
from app.api.v1.endpoints import job, project


api_router = APIRouter()

api_router.include_router(job.router, prefix="/job", tags=["jobs"])
api_router.include_router(project.router, prefix="/project", tags=["projects"])
