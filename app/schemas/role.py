from pydantic import BaseModel
from datetime import datetime

class RoleCreate(BaseModel):
    name: str

class RoleResponse(BaseModel):
    id: int
    name: str
    created_at: datetime
    created_by: int | None

    class Config:
        from_attributes = True
