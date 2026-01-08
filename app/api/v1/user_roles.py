from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.crud import user_role as user_role_crud

router = APIRouter(
    prefix="/users",
    tags=["User Roles"]
)

@router.post("/{user_id}/roles/{role_id}", status_code=204)
def assign_role(
    user_id: int,
    role_id: int,
    db: Session = Depends(get_db),
):
    user_role_crud.assign_role_to_user(
        db=db,
        user_id=user_id,
        role_id=role_id,
    )

@router.delete("/{user_id}/roles/{role_id}", status_code=204)
def remove_role(
    user_id: int,
    role_id: int,
    db: Session = Depends(get_db)
):
    user_role_crud.remove_role_from_user(
        db=db,
        user_id=user_id,
        role_id=role_id
    )