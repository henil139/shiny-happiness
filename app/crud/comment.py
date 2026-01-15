from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.models.comment import Comment
from app.models.task import Task


def create_comment(db: Session, task_id: int, content: str, user_id: int) -> Comment:
    """Create a new comment on a task."""
    # Verify task exists
    task = db.query(Task).filter(Task.id == task_id, Task.is_deleted == False).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    comment = Comment(
        task_id=task_id,
        content=content,
        created_by=user_id
    )
    db.add(comment)
    db.commit()
    db.refresh(comment)
    return comment


def get_task_comments(db: Session, task_id: int) -> list[Comment]:
    """Get all comments for a task."""
    return (
        db.query(Comment)
        .filter(Comment.task_id == task_id, Comment.is_deleted == False)
        .order_by(Comment.created_at.asc())
        .all()
    )


def delete_comment(db: Session, comment_id: int, user_id: int, is_admin: bool = False) -> None:
    """Delete a comment (soft delete). User can only delete their own comments unless admin."""
    comment = db.query(Comment).filter(Comment.id == comment_id, Comment.is_deleted == False).first()
    if not comment:
        raise HTTPException(status_code=404, detail="Comment not found")
    
    if comment.created_by != user_id and not is_admin:
        raise HTTPException(status_code=403, detail="You can only delete your own comments")
    
    comment.is_deleted = True
    db.commit()
