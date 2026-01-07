from sqlalchemy import Integer, Column, String, DateTime, ForeignKey
from app.core.database import Base



class UserRole(Base):
    __tablename__ = 'user_roles'
    user_id = Column(Integer, ForeignKey("users.id"), primary_key=True)
    role_id = Column(Integer, ForeignKey("roles.id"),primary_key=True)
    assigned_at = Column(DateTime)
    assigned_by = Column(Integer, ForeignKey("users.id"))
    updated_at = Column(DateTime)
    updated_by = Column(Integer, ForeignKey("users.id"))
