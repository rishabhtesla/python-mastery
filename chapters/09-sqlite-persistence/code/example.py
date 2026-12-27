"""Chapter 09 runnable example: parameterized SQLite persistence."""

from pathlib import Path
from tempfile import TemporaryDirectory

from python_mastery.core.study_plan import StudyTask
from python_mastery.storage.sqlite_tasks import SqliteTaskRepository


def main() -> None:
    with TemporaryDirectory() as directory:
        repository = SqliteTaskRepository(Path(directory) / "tasks.sqlite3")
        repository.initialize()
        task = StudyTask("Learn parameterized SQL", completed=True)
        repository.save(task)
        print(f"loaded={repository.find(task.title)}")


if __name__ == "__main__":
    main()
