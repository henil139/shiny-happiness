from datetime import datetime
from typing import Optional

from pydantic import BaseModel

from app.schemas.audit_log import UserBrief


class CommentCreate(BaseModel):
    """Schema for creating a comment."""
    content: str


class CommentResponse(BaseModel):
    """Response schema for comment entries."""
    id: int
    task_id: int
    content: str
    created_at: Optional[datetime] = None
    user_id: Optional[int] = None
    user: Optional[UserBrief] = None

    class Config:
        from_attributes = True
