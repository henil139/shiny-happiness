from sqlalchemy.orm import Session
from app.models.role import Role
from app.schemas.role import RoleCreate


def create_role(
    db: Session,
    role_in: RoleCreate,
    created_by: int | None = None
) -> Role:
    role = Role(
        name=role_in.name,
        created_by=created_by
    )
    db.add(role)
    db.commit()
    db.refresh(role)
    return role


def get_role_by_id(db: Session, role_id: int) -> Role | None:
    return db.query(Role).filter(Role.id == role_id).first()


def get_role_by_name(db: Session, name: str) -> Role | None:
    return db.query(Role).filter(Role.name == name).first()


def get_roles(db: Session) -> list[Role]:
    return db.query(Role).all()

