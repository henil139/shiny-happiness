from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.dependencies import get_current_user
from app.models.user import User
from app.schemas.user import UserCreate, UserResponse
from app.crud.user import create_user

router = APIRouter(prefix="/users", tags=["Users"])

@router.post("", response_model=UserResponse)
def create(user_in: UserCreate, db: Session = Depends(get_db)):
    return create_user(db, user_in)

@router.get("", response_model=List[UserResponse])
def read(db: Session = Depends(get_db)):
    users = db.query(User).all()
    return users

@router.get("/me")
def get_me(current_user=Depends(get_current_user)):
    return {
        "message": "Protected route",
        "user": current_user
    }



