from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from starlette import status

from app.core.security import hash_password
from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate


def create_user(db: Session, data: UserCreate) -> User:
    existing = db.query(User).filter(User.email == data.email).first()
    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already exists"
        )
    user = User(
        username=data.username,
        email=str(data.email),
        password=hash_password(data.password),
        is_deleted=False
    )
    db.add(user)
    db.refresh(user)
    return user

def get_users(db: Session) -> list[type[User]]:
    return db.query(User).filter(User.is_deleted == False).all()


def get_user_by_email(db: Session, email: str) -> User | None:
    return (
        db.query(User)
        .filter(
            User.email == email.lower(),
            User.is_deleted == False
        )
        .first()
    )


def get_user(db: Session, user_id: int) -> User | None:
    return (
        db.query(User)
        .filter(
            User.id == user_id,
            User.is_deleted == False
        )
        .first()
    )

def update_user(db: Session, user: User, data: UserUpdate) -> User:
    update_data = data.model_dump(exclude_unset=True)
    if "email" in update_data:
        new_email = update_data["email"].lower()
        if new_email != user.email:
            existing = (
                db.query(User)
                .filter(
                    User.email == new_email,
                    User.id != user.id,
                    User.is_deleted == False
                )
                .first()
            )
            if existing:
                raise HTTPException(
                    status_code=status.HTTP_409_CONFLICT,
                    detail="Email already in use"
                )

        update_data["email"] = new_email

    if "password" in update_data:
        user.password = hash_password(update_data.pop("password"))

    for field, value in update_data.items():
        setattr(user, field, value)

    db.commit()
    db.refresh(user)
    return user

def delete_user(db: Session, user: User) -> None:
    user.is_deleted = True
    db.commit()





