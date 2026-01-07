from sqlalchemy import Column, Integer, String
from app.models.audited_base import AuditedBase


class Role(AuditedBase):
    __tablename__ = 'roles'
    id = Column(Integer, primary_key=True)
    name = Column(String(50), nullable=False)
