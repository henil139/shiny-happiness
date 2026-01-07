from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class RoleCreate(BaseModel):
    role_name: str


class RoleUpdate(BaseModel):
    role_name: Optional[str] = None


class RoleResponse(BaseModel):
    id: int
    role_name: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
