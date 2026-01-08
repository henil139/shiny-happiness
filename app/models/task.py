from sqlalchemy import Integer, Column, String, ForeignKey, Enum, DateTime

from app.models.audited_base import AuditedBase
from app.models.enums import TaskStatus, TaskPriority


class Task(AuditedBase):
    __tablename__ = "tasks"
    id = Column(Integer, primary_key=True)
    title = Column(String(50), nullable=False)
    description = Column(String(500), nullable=False)
    status = Column(
        Enum(
            TaskStatus,
            name="task_status",
            native_enum=True,
            create_constraint=False
        ),
        default=TaskStatus.to_do,
        nullable=False
    )
    priority = Column(
        Enum(
            TaskPriority,
            name="task_priority",
            native_enum=True,
            create_constraint=False
        ),
        default=TaskPriority.medium,
        nullable=False
    )
    due_date = Column(DateTime, nullable=False)
    assigned_to = Column(Integer, ForeignKey("users.id"), nullable=False)
    project_id = Column(Integer, ForeignKey('projects.id'), nullable=False)