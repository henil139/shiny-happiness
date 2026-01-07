from datetime import datetime
from typing import Optional

from pydantic import BaseModel

from app.schemas.audited_base_model import AuditedBaseModel


class CreateProject(BaseModel):
    title: str
    description: str
    start_date: Optional[datetime]
    end_date: Optional[datetime]

class UpdateProject(BaseModel):
    title: Optional[str]
    description: Optional[str]
    start_date: Optional[datetime]
    end_date: Optional[datetime]

class ResponseProject(AuditedBaseModel):
    id: int
    title: str
    description: str
    start_date: Optional[datetime]
    end_date: Optional[datetime]