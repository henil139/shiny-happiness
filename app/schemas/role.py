import re

from pydantic import BaseModel, field_validator, Field
from typing import Optional
from datetime import datetime


class RoleCreate(BaseModel):
    name: str = Field(min_length=3, max_length=50)
    @field_validator("name")
    def validate_name(cls, value: str) -> str:
        return validate_name(value)


class RoleUpdate(BaseModel):
    name: Optional[str] = None
    @field_validator("name")
    def validate_name(cls, value: str) -> str:
        return validate_name(value)


class RoleResponse(BaseModel):
    id: int
    name: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

def validate_name(value: str) -> str:
    value = value.strip()

    if not re.fullmatch(r"[a-zA-Z]+", value):
        raise ValueError("Role name must contain only letters (a-z, A-Z)")

    return value
