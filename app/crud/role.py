from sqlalchemy.orm import Session
from app.models.role import Role
from app.schemas.role import RoleCreate, RoleUpdate

def create_role(db: Session, data: RoleCreate):
    role = Role(**data.model_dump())
    db.add(role)
    db.commit()
    db.refresh(role)
    return role


def get_role(db: Session, role_id: int):
    return db.query(Role).filter(
        Role.id == role_id,
        Role.is_deleted == False
    ).first()


def get_roles(db: Session):
    return db.query(Role).filter(Role.is_deleted == False).all()


def update_role(db: Session, role: Role, data: RoleUpdate):
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(role, field, value)
    db.commit()
    db.refresh(role)
    return role


def delete_role(db: Session, role: Role):
    role.is_deleted = True
    db.commit()
