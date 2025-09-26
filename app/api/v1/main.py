"""Main API v1"""

from fastapi import APIRouter
from app.api.v1.endpoints import agent_trace, job, project, ai_model


api_router = APIRouter()

api_router.include_router(job.router, prefix="/job", tags=["jobs"])
api_router.include_router(project.router, prefix="/project", tags=["projects"])
api_router.include_router(ai_model.router, prefix="/ai-model", tags=["ai-models"])
api_router.include_router(
    agent_trace.router, prefix="/agent-trace", tags=["agent-traces"]
)
