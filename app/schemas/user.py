from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime

from app.schemas.audited_base_model import AuditedBaseModel


class UserCreate(BaseModel):
    username: str = Field( min_length=5, max_length=50)
    email: EmailStr
    password: str = Field(min_length=8, max_length=50)


class UserUpdate(BaseModel):
    username: Optional[str] = None
    email: Optional[EmailStr] = None
    password: Optional[str] = None


class UserResponse(AuditedBaseModel):
    id: int
    username: str
    email: EmailStr

    class Config:
        from_attributes = True
