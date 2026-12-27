"""Chapter 10 runnable example: exercise the FastAPI contract in-process."""

from fastapi.testclient import TestClient

from python_mastery.api.app import ApiTaskStore, app, get_store


def main() -> None:
    store = ApiTaskStore()
    app.dependency_overrides[get_store] = lambda: store
    try:
        with TestClient(app) as client:
            created = client.post(
                "/tasks",
                json={"title": "Review FastAPI", "priority": 4},
            )
            print(f"create-status={created.status_code}, body={created.json()}")
            completed = client.post(f"/tasks/{created.json()['id']}/complete")
            print(f"complete-status={completed.status_code}, body={completed.json()}")
            invalid = client.post("/tasks", json={"title": "", "priority": 10})
            print(f"invalid-status={invalid.status_code}")
    finally:
        # Overrides are process-global on the app object, so always clean them up.
        app.dependency_overrides.clear()


if __name__ == "__main__":
    main()
