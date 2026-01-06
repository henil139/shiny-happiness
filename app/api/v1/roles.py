from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.role import RoleCreate, RoleResponse
from app.crud.role import create_role, get_roles

router = APIRouter(prefix="/roles", tags=["Roles"])

@router.post("", response_model=RoleResponse)
def create(role_in: RoleCreate, db: Session = Depends(get_db)):
    return create_role(db, role_in)


@router.get("", response_model=list[RoleResponse])
def list_roles(db: Session = Depends(get_db)):
    return get_roles(db)
