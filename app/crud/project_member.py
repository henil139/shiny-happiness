from sqlalchemy.orm import Session
from sqlalchemy import select, insert, update
from fastapi import HTTPException, status

from app.models.user import User
from app.models.project import Project
from app.models.project_member import project_members


def add_user_to_project(
    db: Session,
    project_id: int,
    user_id: int,
    created_by: int | None = None,
):
    # 1️⃣ Check user exists
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )

    # 2️⃣ Check project exists
    project = db.query(Project).filter(Project.id == project_id).first()
    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found",
        )

    # 3️⃣ Check membership already exists (and not deleted)
    exists_stmt = select(project_members).where(
        project_members.c.project_id == project_id,
        project_members.c.user_id == user_id,
        project_members.c.is_deleted == False,
    )

    if db.execute(exists_stmt).first():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="User already added to project",
        )

    # 4️⃣ Check if there's a soft-deleted membership to reactivate
    deleted_exists_stmt = select(project_members).where(
        project_members.c.project_id == project_id,
        project_members.c.user_id == user_id,
        project_members.c.is_deleted == True,
    )
    
    if db.execute(deleted_exists_stmt).first():
        # Reactivate the soft-deleted membership
        reactivate_stmt = (
            update(project_members)
            .where(
                project_members.c.project_id == project_id,
                project_members.c.user_id == user_id,
            )
            .values(is_deleted=False, created_by=created_by)
        )
        db.execute(reactivate_stmt)
        db.commit()
        return {"message": "User added to project"}

    # 5️⃣ Insert new membership
    db.execute(
        insert(project_members).values(
            project_id=project_id,
            user_id=user_id,
            created_by=created_by,
        )
    )
    db.commit()

    return {"message": "User added to project"}


def remove_user_from_project(
    db: Session,
    project_id: int,
    user_id: int,
):
    from app.models.task import Task
    from app.models.enums import TaskStatus
    
    # Check if user has active (non-completed) tasks in this project
    active_tasks = (
        db.query(Task)
        .filter(
            Task.project_id == project_id,
            Task.assigned_to == user_id,
            Task.status != TaskStatus.completed,
            Task.is_deleted == False,
        )
        .first()
    )
    
    if active_tasks:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cannot remove user. They have active tasks assigned. Complete or reassign their tasks first.",
        )
    
    # Soft delete membership
    update_stmt = (
        update(project_members)
        .where(
            project_members.c.project_id == project_id,
            project_members.c.user_id == user_id,
            project_members.c.is_deleted == False,
        )
        .values(is_deleted=True)
    )

    result = db.execute(update_stmt)
    db.commit()

    if result.rowcount == 0:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not in project",
        )

    return {"message": "User removed from project"}


def get_project_members(db: Session, project_id: int):
    return (
        db.query(User)
        .join(
            project_members,
            project_members.c.user_id == User.id
        )
        .filter(
            project_members.c.project_id == project_id,
            project_members.c.is_deleted == False
        )
        .all()
    )

def get_user_projects(db: Session, user_id: int):
    return (
        db.query(Project)
        .join(
            project_members,
            project_members.c.project_id == Project.id
        )
        .filter(
            project_members.c.user_id == user_id,
            project_members.c.is_deleted == False
        )
        .all()
    )