from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.models.user import User
from app.models.role import Role
from app.models.user_role import user_roles


def assign_role_to_user(
    db: Session,
    user_id: int,
    role_name: str,
    assigned_by: int
):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    role = db.query(Role).filter(Role.name == role_name).first()
    if not role:
        raise HTTPException(status_code=404, detail="Role not found")

    exists = (
        db.query(user_roles)
        .filter(
            user_roles.c.user_id == user_id,
            user_roles.c.role_id == role.id
        )
        .first()
    )
    if exists:
        raise HTTPException(status_code=400, detail="User already has this role")

    db.execute(
        user_roles.insert().values(
            user_id=user_id,
            role_id=role.id,
            assigned_by=assigned_by
        )
    )
    db.commit()

    return {"message": f"Role '{role_name}' assigned to user"}


def remove_role_from_user(
    db: Session,
    user_id: int,
    role_name: str
):
    role = db.query(Role).filter(Role.name == role_name).first()
    if not role:
        raise HTTPException(status_code=404, detail="Role not found")

    result = db.execute(
        user_roles.delete().where(
            user_roles.c.user_id == user_id,
            user_roles.c.role_id == role.id
        )
    )

    if result.rowcount == 0:
        raise HTTPException(status_code=404, detail="User does not have this role")

    db.commit()
    return {"message": f"Role '{role_name}' removed from user"}
