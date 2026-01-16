from typing import List

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import get_current_user
from app.crud import audit_log as audit_log_crud
from app.models.user import User
from app.schemas.audit_log import AuditLogResponse, UserBrief


router = APIRouter(prefix="/audit-logs", tags=["Audit Logs"])


@router.get("", response_model=List[AuditLogResponse])
def get_audit_logs(
    task_id: int = Query(None, description="Filter by task ID"),
    limit: int = Query(100, description="Limit results"),
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    
    if task_id:
        logs = audit_log_crud.get_task_audit_logs(db, task_id)
    else:
        logs = audit_log_crud.get_all_audit_logs(db, limit)
    
    result = []
    for log in logs:
        old_values = log.changed_data.get("old_values") if log.changed_data else {}
        new_values = log.changed_data.get("new_values") if log.changed_data else {}
        
        # Look up usernames for assignee changes
        old_assignee = None
        new_assignee = None
        if "assigned_to" in old_values and old_values["assigned_to"]:
            user = db.query(User).filter(User.id == old_values["assigned_to"]).first()
            if user:
                old_assignee = UserBrief.model_validate(user)
        if "assigned_to" in new_values and new_values["assigned_to"]:
            user = db.query(User).filter(User.id == new_values["assigned_to"]).first()
            if user:
                new_assignee = UserBrief.model_validate(user)
        
        result.append(AuditLogResponse(
            id=log.id,
            table_name=log.table_name,
            record_id=log.record_id,
            operation=log.operation,
            old_values=old_values,
            new_values=new_values,
            old_assignee=old_assignee,
            new_assignee=new_assignee,
            created_at=log.changed_at,
            user=UserBrief.model_validate(log.user) if log.user else None
        ))
    
    return result
