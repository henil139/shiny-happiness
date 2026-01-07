from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core.security import hash_password
from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate


def create_user(db: Session, data: UserCreate) -> User:
    user = User(
        username=data.username,
        email=str(data.email),
        password=hash_password(data.password)
    )

    db.add(user)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise ValueError("Email already exists")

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
        update_data["email"] = update_data["email"].lower()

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





