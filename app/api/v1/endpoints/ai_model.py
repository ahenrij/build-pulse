"""Pipeline resource endpoints."""

from typing import List, Optional
from fastapi import APIRouter, Depends, File, Form, UploadFile
from fastapi.responses import StreamingResponse
from app.enums.model_type_enum import ModelTypeEnum
from app.schemas.ai_model import AIModelCreate
from app.api import dependencies, responses
from app import schemas, dao
from sqlalchemy.orm import Session
from fastapi_filter import FilterDepends
from app.filters import AIModelFilter
from app.dao.ai_model_dao import ai_model

router = APIRouter()


@router.get("/", response_model=List[schemas.AIModel])
async def search_ai_models(
    *,
    ai_model_filter: AIModelFilter = FilterDepends(AIModelFilter),
    db: Session = Depends(dependencies.get_db),
):
    """Query AI models."""
    return await dao.ai_model.filter_ai_models(db, filter=ai_model_filter)


@router.get("/file", response_class=StreamingResponse)
async def get_ai_model_file(
    project_id, model_type, db: Session = Depends(dependencies.get_db)
):
    """Query model file by projectId and model type."""
    obj = dao.ai_model.get_last_model(db, project_id, model_type)
    if not obj:
        return responses.not_found(f"AI Model for project id {project_id} not found")

    def file_stream():
        yield obj.model

    headers = {
        "Content-Disposition": f'attachment; filename="model_{project_id}_{obj.version}.pkl"'
    }
    return StreamingResponse(
        file_stream(),
        media_type="application/octet-stream",
        headers=headers,
    )


@router.post("/")
async def insert_ai_model(
    *,
    project_id: int = Form(...),
    version: str = Form(...),
    description: Optional[str] = None,
    model: UploadFile = File(...),
    model_type: ModelTypeEnum = Form(...),
    db: Session = Depends(dependencies.get_db),
):
    """Integrate a new model."""
    file_bytes = await model.read()
    model_metadata = AIModelCreate(
        project_id=project_id,
        version=version,
        description=description,
        model_type=model_type,
    )
    existing_versions = ai_model.all_versions(db, project_id, model_type)
    if existing_versions and version in existing_versions:
        return responses.conflict_error(f"Version {version} already exists")

    db_obj = ai_model.insert_model(db, obj_in=model_metadata, raw_bytes=file_bytes)
    return responses.success(f"Model created with id {db_obj.id}")
