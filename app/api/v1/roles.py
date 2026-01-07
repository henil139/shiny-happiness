from typing import List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.role import RoleCreate, RoleUpdate, RoleResponse
from app.crud import role as role_crud

router = APIRouter(prefix="/roles", tags=["Roles"])

@router.post("", response_model=RoleResponse)
def create_role(data: RoleCreate, db: Session = Depends(get_db)):
    return role_crud.create_role(db, data)

@router.get("/{role_id}", response_model=RoleResponse)
def get_role(role_id: int, db: Session = Depends(get_db)):
    role = role_crud.get_role(db, role_id)
    if not role:
        raise HTTPException(404, "Role not found")
    return role

@router.get("", response_model=List[RoleResponse])
def get_all_roles(db: Session = Depends(get_db)):
    return role_crud.get_roles(db)

@router.put("/{role_id}", response_model=RoleResponse)
def update_role(role_id: int, data: RoleUpdate, db: Session = Depends(get_db),):
    return role_crud.update_role(db, role_id, data)