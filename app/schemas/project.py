from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field

from app.schemas.audited_base_model import AuditedBaseModel


class CreateProject(BaseModel):
    title: str = Field(min_length=5)
    description: str = Field(min_length=20)

class UpdateProject(BaseModel):
    title: Optional[str] = Field(min_length=5)
    description: Optional[str] = Field(min_length=20)

class ResponseProject(AuditedBaseModel):
    id: int
    title: str
    description: str