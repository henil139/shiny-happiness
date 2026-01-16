from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import get_current_user
from app.crud import task as task_crud
from app.models.project import Project
from app.models.user import User
from app.schemas.audit_log import UserBrief
from app.schemas.task import ProjectBrief, TaskCreate, TaskDetailResponse, TaskResponse, TaskUpdate


router = APIRouter(prefix="/projects/{project_id}/tasks", tags=["tasks"])


@router.get("", response_model=list[TaskResponse])
def get_tasks(
    project_id: int,
    db: Session = Depends(get_db),
):
    return task_crud.get_tasks(db, project_id)


@router.get("/{task_id}", response_model=TaskDetailResponse)
def get_task(
    project_id: int,
    task_id: int,
    db: Session = Depends(get_db),
):
    
    task = task_crud.get_task(db, project_id, task_id)
    
    # Get assigned user and project
    assigned_user = None
    if task.assigned_to:
        user = db.query(User).filter(User.id == task.assigned_to).first()
        if user:
            assigned_user = UserBrief.model_validate(user)
    
    project = db.query(Project).filter(Project.id == task.project_id).first()
    project_data = ProjectBrief.model_validate(project) if project else None
    
    return TaskDetailResponse(
        id=task.id,
        title=task.title,
        description=task.description,
        status=task.status,
        priority=task.priority,
        due_date=task.due_date,
        assigned_to=task.assigned_to,
        project_id=task.project_id,
        project=project_data,
        assigned_user=assigned_user
    )



@router.post("", response_model=TaskResponse)
def create_task(
    project_id: int,
    data: TaskCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return task_crud.create_task(db, project_id, data)


@router.put("/{task_id}", response_model=TaskResponse)
def update_task(
    project_id: int,
    task_id: int,
    data: TaskUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return task_crud.update_task(db, project_id, task_id, data, current_user)


@router.delete("/{task_id}")
def delete_task(
    project_id: int,
    task_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    task_crud.delete_task(db, project_id, task_id, current_user)
    return {"message": "Task deleted"}

