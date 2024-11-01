"""Pipeline resource endpoints."""

from typing import List
from fastapi import APIRouter, Depends
from app.api import dependencies
from app import schemas, dao
from sqlalchemy.orm import Session


router = APIRouter()


@router.get("/", response_model=List[schemas.Project])
async def list_projects(
    *, db: Session = Depends(dependencies.get_db), skip: int = 0, limit: int = 100
):
    """Retrieve projects list."""
    projects = dao.project.find_all(db, skip=skip, limit=limit)
    return projects
