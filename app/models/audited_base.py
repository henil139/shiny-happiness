from sqlalchemy import Column, DateTime, Integer, ForeignKey, Boolean, func
from app.core.database import Base

class AuditedBase(Base):
    __abstract__ = True

    created_at = Column(
        DateTime,
        server_default=func.now(),
        nullable=False
    )
    created_by = Column(
        Integer,
        ForeignKey("users.id", ondelete="SET NULL"),
        nullable=True
    )

    updated_at = Column(
        DateTime,
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )
    updated_by = Column(
        Integer,
        ForeignKey("users.id", ondelete="SET NULL"),
        nullable=True
    )

    is_deleted = Column(Boolean, default=False, nullable=False)
