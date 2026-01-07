from sqlalchemy import Table, Column, Integer, ForeignKey, DateTime, func
from app.core.database import Base

user_roles = Table(
    "user_roles",
    Base.metadata,
    Column("user_id", Integer, ForeignKey("users.id", ondelete="CASCADE"), primary_key=True),
    Column("role_id", Integer, ForeignKey("roles.id", ondelete="CASCADE"), primary_key=True),
    Column("assigned_at", DateTime, server_default=func.now()),
    Column("assigned_by", Integer, ForeignKey("users.id", ondelete="SET NULL")),
    Column("updated_at", DateTime, server_default=func.now(), onupdate=func.now()),
    Column("updated_by", Integer, ForeignKey("users.id", ondelete="SET NULL")),
)
