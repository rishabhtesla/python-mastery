from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class StudyTask:
    title: str
    completed: bool = False

    def __post_init__(self) -> None:
        if not self.title.strip():
            raise ValueError("task title must not be blank")


@dataclass(frozen=True, slots=True)
class StudyPlan:
    """Value-oriented plan; tuple storage prevents caller list aliases."""

    tasks: tuple[StudyTask, ...]

    @classmethod
    def from_tasks(cls, tasks: list[StudyTask]) -> "StudyPlan":
        # Converting at the boundary means later caller list mutations cannot
        # alter the plan after its validation has completed.
        return cls(tuple(tasks))

    def add(self, task: StudyTask) -> "StudyPlan":
        return StudyPlan(self.tasks + (task,))

    def remaining_titles(self) -> tuple[str, ...]:
        return tuple(task.title for task in self.tasks if not task.completed)
