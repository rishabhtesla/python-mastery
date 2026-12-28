# Learning 05: Python Mastery

A runnable Python 3.12 textbook for interview revision. The project uses a small inventory and study-task domain to connect core language features with testing, SQLite persistence, asyncio, logging and FastAPI.

## Start here

```bash
./scripts/setup
./scripts/doctor
./scripts/test
./scripts/run-examples
```

Run one chapter's colocated example:

```bash
./scripts/run-chapter 04-iterators-generators
```

Start the FastAPI server separately:

```bash
./scripts/run
```

## Where the code is

The repository intentionally has two code layers:

```text
chapters/<chapter>/code/example.py   small runnable example beside the lesson
src/python_mastery/                  reusable application-quality implementation
tests/                               executable behavior and edge cases
```

Every chapter README links directly to its example, canonical source, and tests. You can therefore learn in the chapter folder and then inspect how the same concept fits a normal Python package.

## Current chapter order

| Chapter | Main question |
|---|---|
| [01 Data model and types](chapters/01-data-model-and-types/README.md) | How do values, mutability and `Decimal` affect domain correctness? |
| [02 Functions and errors](chapters/02-functions-and-errors/README.md) | How should functions validate and communicate failure? |
| [03 OOP and dataclasses](chapters/03-oop-dataclasses/README.md) | How do dataclasses and methods protect object invariants? |
| [04 Iterators and generators](chapters/04-iterators-generators/README.md) | When should data be streamed instead of materialized? |
| [05 Decorators and context managers](chapters/05-decorators-context-managers/README.md) | How do wrappers and cleanup scopes work? |
| [06 Typing and protocols](chapters/06-typing-protocols/README.md) | How do structural contracts improve design without inheritance? |
| [07 Asyncio and concurrency](chapters/07-asyncio-concurrency/README.md) | How are independent I/O-like operations composed safely? |
| [08 Logging and testing](chapters/08-logging-testing/README.md) | What makes a test and log useful in production? |
| [09 SQLite persistence](chapters/09-sqlite-persistence/README.md) | How do transactions and parameterized SQL protect data? |
| [10 FastAPI](chapters/10-fastapi/README.md) | How do validation, dependency injection and HTTP contracts fit together? |

## Textbook contract

Each runnable foundation chapter has a detailed explanation, exercises, concrete solution notes, interview revision, five-minute review, source code, and automated tests. Comments explain invariants, ownership, failure boundaries, and trade-offs.

## Advanced path and honest status

Chapters 01–10 are the repository's runnable Python foundation. The [Advanced Modules](docs/advanced/README.md) provide detailed, offline-first study material for the next experienced-interview topics. They are written guides, not additional runnable chapter packs, and they add no live cloud credentials, database services, containers, or undeclared dependencies.

Use [Coverage Map](COVERAGE_MAP.md) to connect interview prompts to existing chapters and advanced guides, [Senior Interview Playbook](SENIOR_INTERVIEW_PLAYBOOK.md) for concise model answers, and [PROGRESS.md](PROGRESS.md) for granular learner checkpoints.

## Scope

The runnable foundation reaches FastAPI request/response validation and a local SQLite persistence example. Written advanced coverage addresses Python execution/object model; data structures, I/O, and security; asyncio, threads, and processes; PostgreSQL, SQLAlchemy, and migrations; production FastAPI/security/contracts; testing, type checking, and observability; packaging, performance, and delivery; and senior scenarios. PostgreSQL, SQLAlchemy, Alembic, Docker, Kubernetes, cloud deployment, and production observability remain deliberately **not runnable locally** in this repository. A local test or simulation does not prove those production behaviors.
