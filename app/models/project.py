

from sqlalchemy import Column, Integer, String, DateTime, ForeignKey

from app.models.audited_base import AuditedBase

class Project(AuditedBase):
    __tablename__ = "projects"
    id = Column(Integer, primary_key=True)
    title = Column(String(50), nullable=False)
    description = Column(String(500), nullable=False)
    start_date = Column(DateTime, nullable=False)
    end_date = Column(DateTime, nullable=False)
