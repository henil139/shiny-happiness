from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import get_current_user
from app.core.authorization import is_admin
from app.crud import comment as comment_crud
from app.schemas.comment import CommentCreate, CommentResponse
from app.schemas.audit_log import UserBrief


router = APIRouter(tags=["Comments"])


@router.get("/tasks/{task_id}/comments", response_model=List[CommentResponse])
def get_task_comments(
    task_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    comments = comment_crud.get_task_comments(db, task_id)
    return [
        CommentResponse(
            id=c.id,
            task_id=c.task_id,
            content=c.content,
            created_at=c.created_at,
            user_id=c.created_by,
            user=UserBrief.model_validate(c.user) if c.user else None
        )
        for c in comments
    ]


@router.post("/tasks/{task_id}/comments", response_model=CommentResponse)
def create_comment(
    task_id: int,
    data: CommentCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    comment = comment_crud.create_comment(db, task_id, data.content, current_user.id)
    return CommentResponse(
        id=comment.id,
        task_id=comment.task_id,
        content=comment.content,
        created_at=comment.created_at,
        user_id=comment.created_by
    )


@router.delete("/comments/{comment_id}")
def delete_comment(
    comment_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    comment_crud.delete_comment(
        db,
        comment_id,
        current_user.id,
        is_admin=is_admin(db, current_user.id)
    )
    return {"message": "Comment deleted"}

