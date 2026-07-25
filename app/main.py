from datetime import datetime, timezone
from typing import Any
from fastapi import FastAPI, HTTPException, status, exceptions
from app.schemas import TaskCreate, TaskRead, TaskUpdate

app = FastAPI(
    title="ToDo API",
    version="0.1.0",
    description="Minha primeira API em FastAPI"
)

# Banco de dados fictício
_tasks: dict[int, dict[str, Any]] = {}
_next_id = 1


@app.get("/")
def health():
    return {"message": "ToDo API online!"}


@app.post("/tasks", response_model=TaskRead, status_code=status.HTTP_201_CREATED)
def create_task(payload: TaskCreate):
    global _next_id

    task = {
        "id": _next_id,
        "created_at": datetime.now(timezone.utc),
        **payload.model_dump(),
    }

    _tasks[_next_id] = task
    _next_id += 1

    return task

@app.get('/tasks', response_model=list[TaskRead])
def get_all_tasks(skip: int = 0, limit: int = 10):
    return list(_tasks.values())[skip : skip + limit]

app.get('/taskas/{task_id}', response_model=TaskRead)
def get_task_by_id(task_id: int):
    task = _tasks.get(task_id)
    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task não encontrada")
    return task

@app.put('/tasks/{task_id}', response_model=TaskRead)
def update_task(task_id: int, payload: TaskUpdate):
    task = _tasks.get(task_id)
    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task não encontrada")
    updates = payload.model_dump(exclude_unset=True)
    task.update(updates)
    return task

@app.delete('/tasks/{task_id}', status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int):
    _tasks.pop(task_id)