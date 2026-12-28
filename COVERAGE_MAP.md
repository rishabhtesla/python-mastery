# Python Coverage Map

This map is a practical revision index, not an audit. It distinguishes what the repository runs locally from the detailed advanced material that is written for offline study.

| Material state | Meaning | Location |
|---|---|---|
| **Runnable foundation** | Chapter docs, colocated example, canonical package code where applicable, and pytest coverage exist. | Chapters 01–10, `src/python_mastery/`, and `tests/`. |
| **Written advanced guide** | Detailed concepts, exercises, model answers, trade-offs, and failure modes exist. No new dependency, service, or production implementation is claimed. | [Advanced Modules](docs/advanced/README.md). |
| **Practice artifact** | Topic map, answer prompts, and learner tracker. | This file, [Senior Interview Playbook](SENIOR_INTERVIEW_PLAYBOOK.md), and [PROGRESS.md](PROGRESS.md). |

## Common mid-level interview topics

| Topic | First runnable lesson | Advanced follow-up | Runnable boundary |
|---|---|---|---|
| Values, aliases, `Decimal`, and immutable domain values | [Chapter 01](chapters/01-data-model-and-types/README.md) | [Execution/object model](docs/advanced/01-execution-object-model.md) | Money and core tests are runnable. |
| Functions, errors, cleanup, and decorator behavior | [Chapters 02 and 05](chapters/02-functions-and-errors/README.md) | [Execution/object model](docs/advanced/01-execution-object-model.md) | Foundation examples/tests are runnable. |
| Dataclasses, OOP, protocols, and boundaries | [Chapters 03 and 06](chapters/03-oop-dataclasses/README.md) | [Execution/object model](docs/advanced/01-execution-object-model.md); [testing/types](docs/advanced/06-testing-types-observability.md) | Study-plan and protocol examples are runnable. |
| Iteration, streaming, memory, and collection choice | [Chapter 04](chapters/04-iterators-generators/README.md) | [Data structures/I-O/security](docs/advanced/02-data-structures-io-security.md); [performance](docs/advanced/07-packaging-performance-delivery.md) | Batch generator is runnable; profiling guidance is written only. |
| Async I/O and task composition | [Chapter 07](chapters/07-asyncio-concurrency/README.md) | [Asyncio/threads/processes](docs/advanced/03-asyncio-threads-processes.md) | Existing `gather` example/tests are runnable; advanced pools/queues are not. |
| Logging, pytest, and API testing | [Chapter 08](chapters/08-logging-testing/README.md) | [Testing/types/observability](docs/advanced/06-testing-types-observability.md) | Current pytest suite is runnable; type/lint/telemetry tools are not configured. |
| SQL parameterization and local transactions | [Chapter 09](chapters/09-sqlite-persistence/README.md) | [PostgreSQL/SQLAlchemy/migrations](docs/advanced/04-postgresql-sqlalchemy-migrations.md) | SQLite only; no PostgreSQL/ORM/migration lab. |
| FastAPI models, dependencies, and errors | [Chapter 10](chapters/10-fastapi/README.md) | [Production FastAPI/security/contracts](docs/advanced/05-production-fastapi-security-contracts.md) | Existing in-process API behavior is runnable; auth/rate-limit/deployment are written only. |

## Common senior interview topics

| Topic | Core material | Demonstrate in an answer | Important boundary |
|---|---|---|---|
| Interpreter and object model | Module 01 | Import side effects, aliases, closures, attribute lookup, cleanup ownership | CPython implementation details are not a portable resource-management contract. |
| Collections, files, and hostile input | Module 02 | Workload-based structure choice, text/bytes boundary, safe parser/path/log behavior | A local parser does not prove safe cloud storage or malware scanning. |
| Asyncio, threads, and processes | Module 03 | Blocking diagnosis, cancellation, bounded concurrency, GIL limits, process serialization | A single-process test does not prove multi-instance throughput/correctness. |
| PostgreSQL, ORM, and migration | Module 04 | Short transactions, query shape, pool budgets, expand–migrate–contract | SQLite tests do not establish PostgreSQL isolation or migration behavior. |
| Production HTTP/API design | Module 05 | Contract evolution, authN versus authZ, limits, idempotency, durable background work | OpenAPI/local validation alone does not secure deployment. |
| Quality and operations | Module 06 | Test layers, type boundaries, redacted structured telemetry, staged quality gates | Current repository does not configure type/lint/metrics/tracing tools. |
| Artifact, performance, and delivery | Module 07 | Reproducible package, measured performance, config, readiness, reversible release | No container/cloud/CI deployment lab exists here. |
| Ambiguous senior scenarios | Module 08 | Clarifying questions, evidence, trade-offs, rollout, and honest limitations | A design answer must name uncertainty rather than invent guarantees. |

## Study order

1. Run the actual foundation first: `./scripts/doctor`, `./scripts/test`, and `./scripts/run-examples`.
2. Complete Chapters 01–06 before advanced execution/object model and data-structure work. These chapters give the vocabulary for aliases, cleanup, protocols, and streaming.
3. Complete Chapters 07–10 before advanced concurrency, persistence, API, and observability work. Re-run their examples and tests before talking about production adaptations.
4. Work Advanced Modules 01–03, then 04–06, then 07–08. Each module builds on the decisions in the prior one.
5. Use the [Senior Interview Playbook](SENIOR_INTERVIEW_PLAYBOOK.md) after each module for a 30-second answer and a two-minute design explanation.
6. Record only personal mastery in [PROGRESS.md](PROGRESS.md). Do not change a written guide into a claim of runnable coverage.

## Labs deliberately not runnable locally

| Area | What the guide supplies | What is intentionally absent |
|---|---|---|
| PostgreSQL/SQLAlchemy/Alembic | Transaction, ORM, pool, query, and migration reasoning | Driver, database server/container, ORM/migration dependency, real migration suite |
| Authentication and rate limiting | Boundary design, authorization, idempotency, threat/failure prompts | Identity provider, password/JWT library, shared limit store, secrets manager |
| Containers and cloud | Artifact, health, IAM/network/readiness questions | Dockerfile, image build, cloud credentials, cluster/terraform/deploy configuration |
| Observability | Event/metric/trace design and privacy constraints | Metrics/tracing backend and SDK configuration |
| Production performance | Measurement plan and trade-offs | Representative load data, load test, production topology, SLO evidence |

The absence is deliberate. This curriculum supports offline preparation without requiring credentials or live internet/cloud access; it does not make claims that a local simulation proves production behavior.
