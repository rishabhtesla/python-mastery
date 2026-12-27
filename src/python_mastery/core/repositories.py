from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol

from python_mastery.core.study_plan import StudyTask


class TaskRepository(Protocol):
    """Structural contract: inheritance is unnecessary for a repository adapter."""

    def save(self, task: StudyTask) -> None: ...

    def find(self, title: str) -> StudyTask | None: ...


@dataclass
class InMemoryTaskRepository:
    _tasks: dict[str, StudyTask]

    def __init__(self) -> None:
        self._tasks = {}

    def save(self, task: StudyTask) -> None:
        self._tasks[task.title] = task

    def find(self, title: str) -> StudyTask | None:
        return self._tasks.get(title)


def persist_and_lookup(repository: TaskRepository, task: StudyTask) -> StudyTask | None:
    repository.save(task)
    return repository.find(task.title)
