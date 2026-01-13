from fastapi import HTTPException
from sqlalchemy.orm import Session
from starlette import status

from app.models.role import Role
from app.models.user import User
from app.models.user_role import user_roles


def is_admin(db: Session, user_id: int) -> bool:
    return (
        db.query(Role)
        .join(user_roles, Role.id == user_roles.c.role_id)
        .filter(
            user_roles.c.user_id == user_id,
            Role.name == "admin",
            Role.is_deleted == False
        )
        .first()
        is not None
    )

def is_task_owner(task, user_id: int) -> bool:
    return task.created_by == user_id

def is_task_assignee(task, user_id: int) -> bool:
    return task.assigned_to == user_id

def authorize_task_action(
    *,
    db: Session,
    task,
    current_user: User,
    allow_admin: bool = True,
    allow_creator: bool = False,
    allow_assignee: bool = False,
):
    if allow_admin and is_admin(db, current_user.id):
        return

    if allow_creator and is_task_owner(task, current_user.id):
        return

    if allow_assignee and is_task_assignee(task, current_user.id):
        return

    raise HTTPException(
        status_code=status.HTTP_403_FORBIDDEN,
        detail="You are not allowed to perform this action"
    )


