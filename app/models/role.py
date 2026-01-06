from datetime import datetime
from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from app.core.database import Base

class Role(Base):
    __tablename__ = 'roles'
    id = Column(Integer, primary_key=True)
    name = Column(String(50), nullable=False)
    created_at = Column(DateTime, default=datetime.now())
    created_by = Column(Integer, ForeignKey("users.id"))