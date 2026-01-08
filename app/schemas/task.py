from pydantic import BaseModel
from typing import Optional
from datetime import datetime

from app.models.enums import TaskStatus, TaskPriority
from app.schemas.audited_base_model import AuditedBaseModel


class TaskCreate(BaseModel):
    title: str
    description: str
    status: Optional[TaskStatus]
    priority: Optional[TaskPriority]
    due_date: Optional[datetime]
    assigned_to: Optional[int]
    project_id: int

class TaskUpdate(BaseModel):
    title: Optional[str]
    description: Optional[str]
    status: Optional[TaskStatus]
    priority: Optional[TaskPriority]
    due_date: Optional[datetime]
    assigned_to: Optional[int]

class TaskResponse(AuditedBaseModel):
    id: int
    title: str
    description: str
    status: Optional[TaskStatus]
    priority: Optional[TaskPriority]
    due_date: Optional[datetime]
    assigned_to: Optional[int]
    project_id: int
    class Config:
        from_attributes = True