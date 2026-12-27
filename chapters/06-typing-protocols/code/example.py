"""Chapter 06 runnable example: structural typing through a Protocol."""

from python_mastery.core.repositories import persist_and_lookup
from python_mastery.core.study_plan import StudyTask


class RecordingRepository:
    """Satisfies TaskRepository structurally without inheriting from it."""

    def __init__(self) -> None:
        self.saved: list[StudyTask] = []

    def save(self, task: StudyTask) -> None:
        self.saved.append(task)

    def find(self, title: str) -> StudyTask | None:
        return next((task for task in self.saved if task.title == title), None)


def main() -> None:
    repository = RecordingRepository()
    found = persist_and_lookup(repository, StudyTask("Understand Protocol"))
    print(f"found={found}, recorded={repository.saved}")


if __name__ == "__main__":
    main()
