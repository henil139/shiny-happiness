from fastapi import HTTPException
from sqlalchemy.orm import Session
from starlette import status

from app.models.role import Role
from app.schemas.role import RoleCreate, RoleUpdate

def create_role(db: Session, data: RoleCreate) -> Role:
    existing = (
        db.query(Role)
        .filter(
            Role.name == data.name,
            Role.is_deleted == False
        )
        .first()
    )
    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Role already exists"
        )

    role = Role(
        name=data.name,
        is_deleted=False
    )

    db.add(role)
    db.commit()
    db.refresh(role)
    return role


def get_role(db: Session, role_id: int) -> Role | None:
    return (
        db.query(Role)
        .filter(
            Role.id == role_id,
            Role.is_deleted == False
        )
        .first()
    )



def get_roles(db: Session) -> list[type[Role]]:
    return (
        db.query(Role)
        .filter(Role.is_deleted == False)
        .all()
    )



def update_role(db: Session, role: Role, data: RoleUpdate) -> Role:
    update_data = data.model_dump(exclude_unset=True)

    if "name" in update_data:
        new_name = update_data["name"]

        if new_name != role.name:
            existing = (
                db.query(Role)
                .filter(
                    Role.name == new_name,
                    Role.id != role.id,
                    Role.is_deleted == False
                )
                .first()
            )
            if existing:
                raise HTTPException(
                    status_code=status.HTTP_409_CONFLICT,
                    detail="Role name already exists"
                )

        role.name = new_name

    for field, value in update_data.items():
        setattr(role, field, value)

    db.commit()
    db.refresh(role)
    return role


def delete_role(db: Session, role: Role) -> None:
    role.is_deleted = True
    db.commit()
