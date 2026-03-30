from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.task import TaskCreate, TaskResponse
from app.crud import task as crud_task


router = APIRouter(
    prefix="/tasks",
    tags=["Tasks"]
)
# @router.get("/")
# def get_tasks():
#     return {"tasks": ["task1", "task2", "task3"]}

@router.post("/", response_model=TaskResponse)
def create_task(task: TaskCreate, db:Session=Depends(get_db)):
    return crud_task.create_task(db, task)

@router.get("/", response_model=list[TaskResponse])
def get_tasks(db:Session=Depends(get_db)):
    return crud_task.get_task(db)

@router.get("/{task_id}", response_model=TaskResponse)
def get_task_by_id(task_id:int, db:Session=Depends(get_db)):
    # task=crud_task.get_tasks(db)
    task=crud_task.get_task_by_id(db, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@router.put("/{task_id}", response_model=TaskResponse)
def update_task(task_id: int, task: TaskCreate, db: Session = Depends(get_db)):
    updated = crud_task.update_task(db, task_id, task)
    if not updated:
        raise HTTPException(status_code=404, detail="Task not found")
    return updated

@router.delete("/{task_id}")
def delete_task(task_id: int, db: Session = Depends(get_db)):
    deleted = crud_task.delete_task(db, task_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"message": "Task deleted"}