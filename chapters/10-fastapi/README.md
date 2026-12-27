# Chapter 10: FastAPI

## Runnable code

- [In-process API example](code/example.py)
- [FastAPI application](../../src/python_mastery/api/app.py)
- [API tests](../../tests/test_api.py)

```bash
../../scripts/run-chapter 10-fastapi
```

Start the live server with `../../scripts/run` and open `http://127.0.0.1:8000/docs`.

FastAPI combines type annotations, Pydantic validation and OpenAPI generation. Request models validate untrusted HTTP input before business code runs. `get_store` is a dependency boundary: production uses the module store for this chapter, while tests override it with a fresh in-memory store.

## Endpoint contract

```text
GET  /health
POST /tasks
GET  /tasks
POST /tasks/{task_id}/complete
```

A malformed task returns HTTP 422 from request validation. Completing an unknown ID returns 404. These are distinct client-visible contracts.

## Break/fix

Remove the dependency override in the test. Observe cross-test state leakage caused by the global store. Restore a fresh test store through FastAPI dependency overrides.
