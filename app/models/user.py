from datetime import datetime

from pydantic import EmailStr
from sqlalchemy import Integer, Column, String, DateTime, ForeignKey
from app.core.database import Base

class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False )
    email = Column(String(100), nullable=False, unique=True )
    password = Column(String(100), nullable=False )
    created_at = Column(DateTime, default=datetime.now())
    created_by = Column(Integer, ForeignKey("users.id"))
