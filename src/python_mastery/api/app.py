from __future__ import annotations

from dataclasses import dataclass, field
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, status
from pydantic import BaseModel, Field


class TaskCreate(BaseModel):
    title: Annotated[str, Field(min_length=1, max_length=120)]
    priority: Annotated[int, Field(ge=1, le=5)] = 3


class TaskResponse(BaseModel):
    id: int
    title: str
    priority: int
    completed: bool


@dataclass
class ApiTaskStore:
    """In-memory adapter for the HTTP chapter; persistence belongs to chapter 09."""

    _tasks: dict[int, TaskResponse] = field(default_factory=dict)
    _next_id: int = 1

    def create(self, request: TaskCreate) -> TaskResponse:
        task = TaskResponse(
            id=self._next_id,
            title=request.title.strip(),
            priority=request.priority,
            completed=False,
        )
        self._tasks[task.id] = task
        self._next_id += 1
        return task

    def list(self) -> list[TaskResponse]:
        return list(self._tasks.values())

    def complete(self, task_id: int) -> TaskResponse | None:
        existing = self._tasks.get(task_id)
        if existing is None:
            return None
        completed = existing.model_copy(update={"completed": True})
        self._tasks[task_id] = completed
        return completed


_store = ApiTaskStore()


def get_store() -> ApiTaskStore:
    # FastAPI resolves this dependency per request. Tests can override it with a
    # clean store rather than leaking global state between cases.
    return _store


app = FastAPI(title="Python Mastery Study Tasks", version="0.1.0")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/tasks", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
def create_task(request: TaskCreate, store: Annotated[ApiTaskStore, Depends(get_store)]) -> TaskResponse:
    return store.create(request)


@app.get("/tasks", response_model=list[TaskResponse])
def list_tasks(store: Annotated[ApiTaskStore, Depends(get_store)]) -> list[TaskResponse]:
    return store.list()


@app.post("/tasks/{task_id}/complete", response_model=TaskResponse)
def complete_task(task_id: int, store: Annotated[ApiTaskStore, Depends(get_store)]) -> TaskResponse:
    task = store.complete(task_id)
    if task is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="task not found")
    return task
