from typing import List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import get_current_user, require_admin
from app.schemas.project import ResponseProject
from app.schemas.user import UserCreate, UserResponse , UserUpdate
from app.crud import user as user_crud
from app.crud import project_member as project_member_crud
from app.crud import user_role as user_role_crud

router = APIRouter(prefix="/users", tags=["Users"])

@router.post("", response_model=UserResponse)
def create_user(data: UserCreate, db: Session = Depends(get_db)):
    try:
        return user_crud.create_user(db, data)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("", response_model=list[UserResponse])
def list_users(db: Session = Depends(get_db)):
    return user_crud.get_users(db)


@router.get("/{user_id}", response_model=UserResponse)
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = user_crud.get_user(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user



@router.put("/{user_id}", response_model=UserResponse)
def update_user(
    user_id: int,
    data: UserUpdate,
    db: Session = Depends(get_db)
):
    user = user_crud.get_user(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    try:
        return user_crud.update_user(db, user, data)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.delete("/{user_id}", status_code=204)
def delete_user(user_id: int, db: Session = Depends(get_db), admin_user = Depends(require_admin)):
    user = user_crud.get_user(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    user_crud.delete_user(db, user)
    return {"message": "User deleted successfully"}


@router.get("/me/tasks")
def get_my_tasks(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Get all tasks assigned to the current user."""
    from app.crud import task as task_crud
    return task_crud.get_user_tasks(db, current_user.id)


@router.get("/protected/{id}")
def get_me(current_user=Depends(get_current_user)):
    return {
        "message": "Protected route",
        "user": current_user
    }

@router.get("/{user_id}/projects", response_model=list[ResponseProject])
def get_user_projects(
    user_id: int,
    db: Session = Depends(get_db)
):
    return project_member_crud.get_user_projects(db, user_id)


@router.post("/{user_id}/roles/{role_name}")
def assign_role(
    user_id: int,
    role_name: str,
    db: Session = Depends(get_db),
    admin_user=Depends(require_admin)
):
    return user_role_crud.assign_role_to_user(
        db,
        user_id=user_id,
        role_name=role_name,
        assigned_by=admin_user.id
    )


@router.delete("/{user_id}/roles/{role_name}")
def remove_role(
    user_id: int,
    role_name: str,
    db: Session = Depends(get_db),
    admin_user=Depends(require_admin)
):
    return user_role_crud.remove_role_from_user(
        db,
        user_id=user_id,
        role_name=role_name
    )




