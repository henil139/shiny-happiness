from typing import List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.authorization import is_admin
from app.core.database import get_db
from app.core.dependencies import get_current_user, require_admin
from app.crud import project as project_crud
from app.crud import project_member as project_member_crud
from app.schemas.project import CreateProject, ResponseProject, UpdateProject
from app.schemas.project_member import AddProjectMember, ProjectMemberResponse
from app.schemas.user import UserResponse


router = APIRouter(prefix="/projects", tags=["projects"])

@router.post("",response_model=ResponseProject)
def create_project(data: CreateProject, db: Session = Depends(get_db), admin_user = Depends(require_admin)):
    try:
        return project_crud.create_project(db, data, admin_user.id)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/{project_id}",response_model=ResponseProject)
def get_project(
    project_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    project = project_crud.get_project(db, project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    
    # Admins can see all projects, regular users only their own
    if not is_admin(db, current_user.id):
        if not project_crud.is_user_project_member(db, project_id, current_user.id):
            raise HTTPException(status_code=403, detail="You are not a member of this project")
    
    return project


@router.get("",response_model=list[ResponseProject])
def get_projects(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    # Admins see all projects, regular users only their own
    if is_admin(db, current_user.id):
        return project_crud.get_projects(db)
    else:
        return project_crud.get_projects_for_user(db, current_user.id)


@router.put("/{project_id}",response_model=ResponseProject)
def update_project(project_id:int,  data: UpdateProject, db: Session = Depends(get_db), admin_user = Depends(require_admin)):
    project = project_crud.get_project(db, project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    try:
        return project_crud.update_project(db, project, data)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.delete("/{project_id}")
def delete_project(project_id: int, db: Session = Depends(get_db), admin_user = Depends(require_admin)):
    project = project_crud.get_project(db, project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    try:
        return project_crud.delete_project(db, project)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/{project_id}/members")
def add_project_member(
    project_id: int,
    data: AddProjectMember,
    db: Session = Depends(get_db),
    admin_user = Depends(require_admin)
):
    return project_member_crud.add_user_to_project(
        db, project_id, data.user_id
    )


@router.get(
    "/{project_id}/members",
    response_model=list[UserResponse]
)
def list_project_members(
    project_id: int,
    db: Session = Depends(get_db)
):
    return project_member_crud.get_project_members(db, project_id)


@router.delete("/{project_id}/members/{user_id}")
def remove_project_member(
    project_id: int,
    user_id: int,
    db: Session = Depends(get_db),
    admin_user = Depends(require_admin)
):
    project_member_crud.remove_user_from_project(db, project_id, user_id)
    return {"message": "User removed from project"}



