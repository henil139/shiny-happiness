from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import get_current_user
from app.crud import task as task_crud
from app.schemas.task import TaskResponse, TaskCreate, TaskUpdate

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.get("",response_model=list[TaskResponse])
def get_task(db: Session = Depends(get_db)):
    try :
        return task_crud.get_tasks(db)
    except Exception as e :
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/{task_id}",response_model=TaskResponse)
def get_task(task_id: int, db: Session = Depends(get_db)) -> TaskResponse|None:
    try :
        return task_crud.get_task(db, task_id)
    except Exception as e :
        raise HTTPException(status_code=400, detail=str(e))
@router.post("",response_model=TaskResponse)
def create_task(data: TaskCreate, db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    try :
        return task_crud.create_task(db, data)
    except Exception as e :
        raise HTTPException(status_code=400, detail=str(e))

@router.put("{task_id}",response_model=TaskResponse)
def update_task(task_id: int, data:TaskUpdate, db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    task = task_crud.get_task(db, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    try :
        return task_crud.update_task(db, task, data)
    except Exception as e :
        raise HTTPException(status_code=400, detail=str(e))

@router.delete("/{task_id}")
def delete_task(task_id: int, db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    task = task_crud.get_task(db, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    try :
        return task_crud.delete_task(db, task_id)
    except Exception as e :
        raise HTTPException(status_code=400, detail=str(e))

