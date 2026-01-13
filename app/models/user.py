from sqlalchemy import Integer, Column, String
from sqlalchemy.orm import relationship

from app.models.audited_base import AuditedBase
from app.models.user_role import user_roles


class User(AuditedBase):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    username = Column(String(50), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    password = Column(String(255), nullable=False)

    roles = relationship(
        "Role",
        secondary=user_roles,
        primaryjoin="User.id == user_roles.c.user_id",
        secondaryjoin="Role.id == user_roles.c.role_id",
        lazy="joined"
    )



