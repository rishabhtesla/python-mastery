from fastapi.testclient import TestClient

from python_mastery.api.app import ApiTaskStore, app, get_store


def test_api_validates_creates_lists_and_completes_task() -> None:
    test_store = ApiTaskStore()
    app.dependency_overrides[get_store] = lambda: test_store
    try:
        with TestClient(app) as client:
            assert client.get("/health").json() == {"status": "ok"}
            invalid = client.post("/tasks", json={"title": "", "priority": 6})
            assert invalid.status_code == 422

            created = client.post("/tasks", json={"title": "Revise asyncio", "priority": 4})
            assert created.status_code == 201
            assert created.json() == {
                "id": 1,
                "title": "Revise asyncio",
                "priority": 4,
                "completed": False,
            }

            assert client.get("/tasks").json() == [created.json()]
            assert client.post("/tasks/1/complete").json()["completed"] is True
            assert client.post("/tasks/404/complete").status_code == 404
    finally:
        app.dependency_overrides.clear()
