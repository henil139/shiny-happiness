import re

from pydantic import BaseModel, EmailStr, Field, field_validator
from typing import Optional
from app.schemas.audited_base_model import AuditedBaseModel


class UserCreate(BaseModel):
    username: str = Field(
        min_length=5,
        max_length=50,
        pattern=r"^[a-zA-Z0-9_]+$",
        description="Only letters, numbers and underscore allowed"
    )
    email: EmailStr
    password: str = Field(min_length=8, max_length=50)

    @field_validator("password")
    @classmethod
    def _password(cls, v):
        return validate_password(v)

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


def validate_password(value: str) -> str:
    if len(value) < 8:
        raise ValueError("Password must be at least 8 characters long")
    if not re.search(r"[A-Z]", value):
        raise ValueError("Password must contain at least one uppercase letter")
    if not re.search(r"[a-z]", value):
        raise ValueError("Password must contain at least one lowercase letter")
    if not re.search(r"[0-9]", value):
        raise ValueError("Password must contain at least one number")
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", value):
        raise ValueError("Password must contain at least one special character")
    return value
