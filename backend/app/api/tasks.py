from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List
from ..db.session import get_db
from ..db.models import Task, User
from ..api.auth import get_current_user
from ..mcp import mcp

router = APIRouter()

class TaskCreate(BaseModel):
    prompt: str

class TaskResponse(BaseModel):
    id: int
    prompt: str
    response: str | None = None
    status: str
    created_at: str

@router.post("/", response_model=TaskResponse)
def create_task(task: TaskCreate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """Create and execute a new task"""
    # Create task record
    db_task = Task(
        user_id=current_user.id,
        prompt=task.prompt,
        status="processing"
    )
    db.add(db_task)
    db.commit()
    db.refresh(db_task)

    try:
        # Process with MCP
        result = mcp.process(task.prompt)

        # Update task with result
        db_task.response = result.content
        db_task.status = "completed"
        db.commit()
        db.refresh(db_task)

        return TaskResponse(
            id=db_task.id,
            prompt=db_task.prompt,
            response=db_task.response,
            status=db_task.status,
            created_at=str(db_task.created_at)
        )
    except Exception as e:
        db_task.status = "failed"
        db.commit()
        raise HTTPException(status_code=500, detail=f"Task processing failed: {str(e)}")

@router.get("/", response_model=List[TaskResponse])
def list_tasks(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """List user's tasks"""
    tasks = db.query(Task).filter(Task.user_id == current_user.id).all()
    return [
        TaskResponse(
            id=task.id,
            prompt=task.prompt,
            response=task.response,
            status=task.status,
            created_at=str(task.created_at)
        )
        for task in tasks
    ]

@router.get("/{task_id}", response_model=TaskResponse)
def get_task(task_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """Get a specific task"""
    task = db.query(Task).filter(Task.id == task_id, Task.user_id == current_user.id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    return TaskResponse(
        id=task.id,
        prompt=task.prompt,
        response=task.response,
        status=task.status,
        created_at=str(task.created_at)
    )
