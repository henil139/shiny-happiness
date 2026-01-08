
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import require_admin
from app.schemas.project import CreateProject, ResponseProject, UpdateProject
from app.crud import project as project_crud

router = APIRouter(
    prefix="/projects", tags=["projects"]
)

@router.post("",response_model=ResponseProject)
def create_project(data: CreateProject, db: Session = Depends(get_db), admin_user = Depends(require_admin)):
    try:
        return project_crud.create_project(db, data, admin_user.id)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("{project_id}",response_model=ResponseProject)
def get_project(project_id: int, db: Session = Depends(get_db)):
    try:
        return project_crud.get_project(db, project_id)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("",response_model=list[ResponseProject])
def get_projects(db: Session = Depends(get_db)):
    try:
        return project_crud.get_projects(db)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.put("{project_id}",response_model=ResponseProject)
def update_project(project_id:int,  data: UpdateProject, db: Session = Depends(get_db), admin_user = Depends(require_admin)):
    project = project_crud.get_project(db, project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    try:
        return project_crud.update_project(db, project, data)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.delete("{project_id}",response_model=ResponseProject)
def delete_project(project_id: int, db: Session = Depends(get_db), admin_user = Depends(require_admin)):
    project = project_crud.get_project(db, project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    try:
        return project_crud.delete_project(db, project)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))



