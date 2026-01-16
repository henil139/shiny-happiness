from typing import List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import get_current_user, require_admin
from app.crud import role as role_crud
from app.schemas.role import RoleCreate, RoleResponse, RoleUpdate

router = APIRouter(prefix="/roles", tags=["Roles"])

@router.post("", response_model=RoleResponse)
def create_role(
    data: RoleCreate,
    db: Session = Depends(get_db),
    admin_user = Depends(require_admin)
):
    return role_crud.create_role(db, data)


@router.get("", response_model=List[RoleResponse])
def list_roles(
    db: Session = Depends(get_db),
):
    return role_crud.get_roles(db)


@router.get("/{role_id}", response_model=RoleResponse)
def get_role(
    role_id: int,
    db: Session = Depends(get_db),
):
    role = role_crud.get_role(db, role_id)
    if not role:
        raise HTTPException(status_code=404, detail="Role not found")
    return role

@router.put("/{role_id}", response_model=RoleResponse)
def update_role(
    role_id: int,
    data: RoleUpdate,
    db: Session = Depends(get_db),
):
    role = role_crud.get_role(db, role_id)
    if not role:
        raise HTTPException(status_code=404, detail="Role not found")

    return role_crud.update_role(db, role, data)

@router.delete("/{role_id}", status_code=204)
def delete_role(
    role_id: int,
    db: Session = Depends(get_db),
):
    role = role_crud.get_role(db, role_id)
    if not role:
        raise HTTPException(status_code=404, detail="Role not found")

    role_crud.delete_role(db, role)
    return "success"