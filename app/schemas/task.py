from pydantic import BaseModel
from typing import Optional
from datetime import datetime

from app.models.enums import TaskStatus, TaskPriority
from app.schemas.audited_base_model import AuditedBaseModel


class TaskCreate(BaseModel):
    title: str
    description: str
    status: Optional[TaskStatus] = None
    priority: Optional[TaskPriority] = None
    due_date: Optional[datetime] = None
    assigned_to: Optional[int] = None

class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[TaskStatus] = None
    priority: Optional[TaskPriority] = None
    due_date: Optional[datetime] = None
    assigned_to: Optional[int] = None

class TaskResponse(AuditedBaseModel):
    id: int
    title: str
    description: str
    status: Optional[TaskStatus] = None
    priority: Optional[TaskPriority] = None
    due_date: Optional[datetime] = None
    assigned_to: Optional[int] = None
    project_id: int
    class Config:
        from_attributes = True