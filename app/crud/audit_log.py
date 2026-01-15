from sqlalchemy.orm import Session

from app.models.audit_log import AuditLog, OperationType


def log_task_change(
    db: Session,
    task_id: int,
    old_values: dict,
    new_values: dict,
    user_id: int
) -> AuditLog:
    """Log a change to a task (status, assigned_to, due_date)."""
    log = AuditLog(
        table_name="tasks",
        record_id=task_id,
        operation=OperationType.update,
        changed_data={
            "old_values": old_values,
            "new_values": new_values
        },
        changed_by=user_id
    )
    db.add(log)
    db.commit()
    db.refresh(log)
    return log


def get_task_audit_logs(db: Session, task_id: int) -> list[AuditLog]:
    """Get all audit logs for a specific task."""
    return (
        db.query(AuditLog)
        .filter(AuditLog.table_name == "tasks", AuditLog.record_id == task_id)
        .order_by(AuditLog.changed_at.desc())
        .all()
    )


def get_all_audit_logs(db: Session, limit: int = 100) -> list[AuditLog]:
    """Get all audit logs (admin view)."""
    return (
        db.query(AuditLog)
        .order_by(AuditLog.changed_at.desc())
        .limit(limit)
        .all()
    )
