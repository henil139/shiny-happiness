from datetime import datetime
from typing import Optional, Any

from pydantic import BaseModel

from app.models.audit_log import OperationType


class UserBrief(BaseModel):
    """Brief user information for audit logs."""
    id: int
    username: str
    email: str

    class Config:
        from_attributes = True


class AuditLogResponse(BaseModel):
    """Response schema for audit log entries."""
    id: int
    table_name: str
    record_id: int
    operation: OperationType
    old_values: Optional[dict[str, Any]] = None
    new_values: Optional[dict[str, Any]] = None
    old_assignee: Optional[UserBrief] = None
    new_assignee: Optional[UserBrief] = None
    created_at: Optional[datetime] = None
    user: Optional[UserBrief] = None

    class Config:
        from_attributes = True
