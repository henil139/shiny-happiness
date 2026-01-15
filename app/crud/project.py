from fastapi import HTTPException
from starlette import status

from app.schemas.project import CreateProject, UpdateProject
from app.models.project import Project
from sqlalchemy.orm import Session


def create_project(db: Session, data:CreateProject, user_id: int) -> Project:
    existing = db.query(Project).filter(Project.title == data.title, Project.is_deleted == False).first()
    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Project already exists"
        )
    project = Project(**data.model_dump(exclude_unset=True), created_by=user_id)
    db.add(project)
    db.commit()
    return project

def get_project(db: Session, project_id: int) -> Project | None:
    return db.query(Project).filter(Project.id == project_id, Project.is_deleted == False).first()

def get_project_by_title(db: Session, title: str) -> Project | None:
    return db.query(Project).filter(Project.title == title,Project.is_deleted == False).first()

def get_projects(db: Session) -> list[type[Project]]:
    return db.query(Project).filter(Project.is_deleted == False).all()


def get_projects_for_user(db: Session, user_id: int) -> list[type[Project]]:
    """Get only projects where user is a member."""
    from app.models.project_member import project_members
    
    return (
        db.query(Project)
        .join(
            project_members,
            project_members.c.project_id == Project.id
        )
        .filter(
            project_members.c.user_id == user_id,
            project_members.c.is_deleted == False,
            Project.is_deleted == False,
        )
        .all()
    )


def is_user_project_member(db: Session, project_id: int, user_id: int) -> bool:
    """Check if user is a member of the project."""
    from app.models.project_member import project_members
    
    result = db.execute(
        project_members.select().where(
            project_members.c.project_id == project_id,
            project_members.c.user_id == user_id,
            project_members.c.is_deleted == False,
        )
    ).first()
    return result is not None


def update_project(db: Session, project: Project, data: UpdateProject) -> Project:
    update_data = data.model_dump(exclude_unset=True)

    if "title" in update_data:
        new_title = update_data["title"]

        if new_title != project.title:
            existing = (
                db.query(Project)
                .filter(
                    Project.title == new_title,
                    Project.id != project.id,
                    Project.is_deleted == False
                )
                .first()
            )
            if existing:
                raise HTTPException(
                    status_code=status.HTTP_409_CONFLICT,
                    detail="Project title already in use"
                )

        project.title = new_title

    for field, value in update_data.items():
        setattr(project, field, value)

    db.commit()
    db.refresh(project)
    return project

def delete_project(db: Session, project: Project) -> None:
    project.is_deleted = True
    db.commit()






