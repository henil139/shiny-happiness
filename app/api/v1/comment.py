from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel

from app.core.database import get_db
from app.core.dependencies import get_current_user
from app.core.authorization import is_admin
from app.crud import comment as comment_crud


router = APIRouter(tags=["Comments"])


class CommentCreate(BaseModel):
    content: str


class CommentResponse(BaseModel):
    id: int
    task_id: int
    content: str
    created_at: str | None
    user_id: int | None
    user: dict | None = None

    class Config:
        from_attributes = True


@router.get("/tasks/{task_id}/comments", response_model=list[CommentResponse])
def get_task_comments(
    task_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    comments = comment_crud.get_task_comments(db, task_id)
    return [
        {
            "id": c.id,
            "task_id": c.task_id,
            "content": c.content,
            "created_at": c.created_at.isoformat() if c.created_at else None,
            "user_id": c.created_by,
            "user": {
                "id": c.user.id,
                "username": c.user.username,
                "email": c.user.email
            } if c.user else None
        }
        for c in comments
    ]


@router.post("/tasks/{task_id}/comments")
def create_comment(
    task_id: int,
    data: CommentCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    comment = comment_crud.create_comment(db, task_id, data.content, current_user.id)
    return {
        "id": comment.id,
        "task_id": comment.task_id,
        "content": comment.content,
        "created_at": comment.created_at.isoformat() if comment.created_at else None,
        "user_id": comment.created_by
    }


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
