from fastapi import HTTPException
from sqlalchemy.orm import Session
from starlette import status

from app.core.authorization import authorize_task_action
from app.crud.user import get_user
from app.models.task import Task
from app.models.project import Project
from app.schemas.task import TaskCreate, TaskUpdate


def _get_project_or_404(db: Session, project_id: int) -> type[Project]:
    project = db.query(Project).filter(Project.id == project_id).first()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    return project


def _get_task_or_404(db: Session, project_id: int, task_id: int) -> type[Task]:
    task = (
        db.query(Task)
        .filter(
            Task.id == task_id,
            Task.project_id == project_id,
            Task.is_deleted == False
        )
        .first()
    )
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


def create_task(db: Session, project_id: int, data: TaskCreate) -> Task:
    _get_project_or_404(db, project_id)

    existing = (
        db.query(Task)
        .filter(Task.title == data.title, Task.project_id == project_id)
        .first()
    )

    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Task already exists"
        )
    given_user = get_user(db, data.assigned_to)
    if not given_user:
        raise HTTPException(status_code=404, detail="User not found")

    task = Task(**data.model_dump(exclude_unset=True), project_id=project_id)
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


def get_task(db: Session, project_id: int, task_id: int) -> type[Task]:
    _get_project_or_404(db, project_id)
    return _get_task_or_404(db, project_id, task_id)


def get_tasks(db: Session, project_id: int) -> list[type[Task]]:
    _get_project_or_404(db, project_id)

    return (
        db.query(Task)
        .filter(Task.project_id == project_id, Task.is_deleted == False)
        .all()
    )


def update_task(db: Session, project_id: int, task_id: int, data: TaskUpdate,current_user) -> type[Task]:


    _get_project_or_404(db, project_id)
    task = _get_task_or_404(db, project_id, task_id)

    authorize_task_action(
        db=db,
        task=task,
        current_user=current_user,
        allow_admin=True,
        allow_creator=True,
        allow_assignee=False,
    )
    update_data = data.model_dump(exclude_unset=True)

    if "title" in update_data:
        existing = (
            db.query(Task)
            .filter(
                Task.title == update_data["title"],
                Task.project_id == project_id,
                Task.id != task.id
            )
            .first()
        )
        if existing:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Task title already in use"
            )

    for field, value in update_data.items():
        setattr(task, field, value)

    db.commit()
    db.refresh(task)
    return task


def delete_task(db: Session, project_id: int, task_id: int, current_user) -> None:
    _get_project_or_404(db, project_id)
    task = _get_task_or_404(db, project_id, task_id)

    authorize_task_action(
        db=db,
        task=task,
        current_user=current_user,
        allow_admin=True,
        allow_creator=True,
        allow_assignee=False,
    )

    task.is_deleted = True
    db.commit()
