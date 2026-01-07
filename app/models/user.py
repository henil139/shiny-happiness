from sqlalchemy import Integer, Column, String
from app.models.audited_base import AuditedBase

class User(AuditedBase):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    username = Column(String(50), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    password = Column(String(255), nullable=False)
