from pathlib import Path

from python_mastery.core.study_plan import StudyTask
from python_mastery.storage.sqlite_tasks import SqliteTaskRepository


def test_sqlite_repository_uses_initialized_schema_and_parameterized_value(tmp_path: Path) -> None:
    repository = SqliteTaskRepository(tmp_path / "tasks.sqlite3")
    repository.initialize()
    task = StudyTask("Learn 'quoted' SQL", completed=True)

    repository.save(task)

    assert repository.find("Learn 'quoted' SQL") == task
    assert repository.find("missing") is None
