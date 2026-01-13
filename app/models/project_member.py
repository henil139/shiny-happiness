from sqlalchemy import Table, Column, Integer, ForeignKey, DateTime, Boolean, func
from app.core.database import Base

project_members = Table(
    "project_members",
    Base.metadata,

    Column("project_id", Integer, ForeignKey("projects.id", ondelete="CASCADE"), primary_key=True),
    Column("user_id", Integer, ForeignKey("users.id", ondelete="CASCADE"), primary_key=True),

    Column("created_at", DateTime, server_default=func.now()),
    Column("created_by", Integer, ForeignKey("users.id", ondelete="SET NULL")),

    Column("updated_at", DateTime, server_default=func.now(), onupdate=func.now()),
    Column("updated_by", Integer, ForeignKey("users.id", ondelete="SET NULL")),

    Column("is_deleted", Boolean, server_default="false"),
)
