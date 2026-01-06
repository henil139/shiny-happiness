from datetime import datetime

from pydantic import BaseModel,Field,EmailStr
class UserCreate(BaseModel):
    name: str = Field(min_length=3,max_length=100)
    email: str
    password: str = Field(min_length=8,max_length=100)

class UserResponse(UserCreate):
    name: str
    email: str
    password: str
    created_at: datetime
    created_by: int | None
    class Config:
        from_attributes = True