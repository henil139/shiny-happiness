from fastapi import HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select, insert, delete
from starlette import status

from app.models.user import User
from app.models.role import Role
from app.models.user_role import user_roles

def assign_role_to_user(
    db: Session,
    user_id: int,
    role_id: int,
    assigned_by: int | None = None,
):

    if not db.query(User).filter(User.id == user_id, User.is_deleted == False).first():
        raise HTTPException(status_code=404, detail="User not found")


    if not db.query(Role).filter(Role.id == role_id, Role.is_deleted == False).first():
        raise HTTPException(status_code=404, detail="Role not found")


    exists = db.execute(
        select(user_roles)
        .where(
            user_roles.c.user_id == user_id,
            user_roles.c.role_id == role_id,
        )
    ).first()

    if exists:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Role already assigned to user"
        )


    db.execute(
        insert(user_roles).values(
            user_id=user_id,
            role_id=role_id,
            assigned_by=assigned_by,
            updated_by=assigned_by,
        )
    )

    db.commit()

def remove_role_from_user(
    db: Session,
    user_id: int,
    role_id: int,
):
    result = db.execute(
        delete(user_roles)
        .where(
            user_roles.c.user_id == user_id,
            user_roles.c.role_id == role_id,
        )
    )

    if result.rowcount == 0:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Role not assigned to user"
        )

    db.commit()

