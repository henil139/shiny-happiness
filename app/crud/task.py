from fastapi import HTTPException
from sqlalchemy.orm import Session
from starlette import status

from app.models.task import Task
from app.schemas.task import TaskCreate, TaskUpdate


def create_task(db: Session, data: TaskCreate) -> Task:
    existing = db.query(Task).filter(Task.id == data.id, Task.is_deleted==False).first()
    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Task already exists"
        )
    task = Task(**data.model_dump(exclude_unset=True))
    db.add(task)
    db.commit()
    db.refresh(task)
    return task

def get_task(db: Session, task_id: int) -> Task|None:
    return db.query(Task).filter(Task.id == task_id).first()
    
def get_tasks(db: Session) -> list[type[Task]]:
    return db.query(Task).all()

def update_task(db: Session, task: Task, update_data: TaskUpdate) -> Task:
    if "title" in update_data:
        new_title = update_data["title"]

        if new_title != task.title:
            existing = (
                db.query(Task)
                .filter(
                    Task.title == new_title,
                    Task.id != task.id,
                    Task.is_deleted == False
                )
                .first()
            )
            if existing:
                raise HTTPException(
                    status_code=status.HTTP_409_CONFLICT,
                    detail="task title already in use"
                )

        task.title = new_title

    for field, value in update_data.items():
        setattr(task, field, value)

    db.commit()
    db.refresh(task)
    return task

def delete_task(db: Session, task_id: int) -> None:
    task = db.query(Task).filter(Task.id == task_id).first()
    task.is_deleted = True

    
    

    