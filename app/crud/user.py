from sqlalchemy.orm import Session
from passlib.context import CryptContext

from app.models.user import User
from app.schemas.user import UserCreate


def create_user(
    db: Session,
    user_in: UserCreate,
    created_by: int | None = None
) -> User:
    user = User(
        name=user_in.name,
        email=user_in.email,
        password=user_in.password,
        created_by=created_by
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user



def list_users(db: Session) -> list[User]:
    return db.query(User).all()
