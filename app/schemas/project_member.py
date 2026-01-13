from datetime import datetime
from pydantic import BaseModel

from app.schemas.audited_base_model import AuditedBaseModel


class AddProjectMember(BaseModel):
    user_id: int


class ProjectMemberResponse(BaseModel):
    id: int
    user_id: int
    project_id: int
    created_at: datetime

    class Config:
        from_attributes = True


class ProjectMemberUser(AuditedBaseModel):
    id: int
    username: str
    email: str

    class Config:
        from_attributes = True
