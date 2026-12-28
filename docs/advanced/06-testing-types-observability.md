# Advanced Module 06: Testing, Type Checking, and Observability

> **Status:** Written offline guide. The repository runs pytest tests in `tests/` and demonstrates logging/testing in [Chapter 08](../../chapters/08-logging-testing/README.md).
>
> **Tool boundary:** Ruff, mypy/pyright, coverage tooling, metrics SDKs, and tracing SDKs are not declared development dependencies here. This guide describes a plan; it does not claim those tools run locally.

## Module contract

Build evidence for behavior through focused tests, static contracts, and production-safe telemetry. Explain coverage limits and distinguish a test double from the real dependency behavior it cannot prove.

## Bite-sized lessons

### 1. Test contracts at the right boundary

**Contract.** Unit tests protect pure/domain decisions; integration tests protect adapters and transactions; API tests protect HTTP behavior; end-to-end tests protect a deployed slice only when such an environment exists.

**Model answer.** “I test the invariant nearest to its owner, then add a smaller number of integration/contract tests at boundaries. I avoid an all-mock suite that passes while SQL, serialization, or HTTP behavior is wrong.”

**Trade-offs.** Unit tests are fast and precise but can mirror implementation. Integration tests find wiring errors but cost setup and can be slower/flakier. Contract tests make provider/client assumptions visible.

**Failure modes.** Testing private implementation rather than outcome, shared state between tests, sleep-based async assertions, mock behavior that differs from production client, and treating coverage percentage as correctness.

**Offline practice.** Classify tests for money parsing, SQLite transaction rollback, FastAPI 422 response, and an external payment-provider timeout. State which one needs a real or controlled integration environment.

### 2. Use fixtures and fakes with explicit scope and reset

**Contract.** A fixture creates known state, yields it to a test, and cleans it up. A fake implements a contract with meaningful behavior; a mock verifies a specific interaction.

**Model answer.** “I use a fake repository when domain behavior matters, a mock at a narrow outbound boundary when I need to assert a call, and fixtures with the smallest safe scope to avoid state leakage.”

**Trade-offs.** Fakes are more realistic but need maintenance. Mocks isolate a unit but couple tests to call sequence. Shared expensive fixtures save time but need reliable reset.

**Failure modes.** Global in-memory state, test order dependence, a fake that does not enforce production constraints, mock assertions for irrelevant implementation steps, and fixtures that hide important data.

**Offline practice.** Design a fake task repository with unique IDs, missing-item behavior, and deterministic ordering. List the production database behaviors it still cannot validate.

### 3. Test asynchronous and concurrent outcomes, not timing luck

**Contract.** A test waits on a condition/operation boundary with a bounded timeout and asserts cancellation, cleanup, ordering, or result semantics explicitly.

**Model answer.** “I control dependencies and clocks where possible, await task completion or cancellation, and test the observable contract. I do not use arbitrary sleeps as proof that a race is fixed.”

**Trade-offs.** Deterministic schedulers/fakes improve reliability but can diverge from real runtime. Stress tests expose some races but do not prove absence of races.

**Failure modes.** Unawaited task warnings, swallowed `CancelledError`, leaked tasks, tests that pass only under one scheduling order, and real network calls in unit tests.

**Offline practice.** Write test cases for a task group where one child fails: result error, sibling cancellation, resource cleanup, and no orphan task. State what a stress test adds but cannot guarantee.

### 4. Types are design feedback, not runtime authorization

**Contract.** Annotations express intended shapes and enable static analysis. Runtime boundaries still validate untrusted values and database/API results.

**Model answer.** “I use concrete types at public boundaries, protocols for narrow capabilities, and generic containers only where they clarify. I run a checker in CI with a ratcheted scope, then fix real ambiguities rather than suppressing broadly.”

**Trade-offs.** Strict typing catches refactors earlier but has adoption cost and may need typed adapters around dynamic frameworks. Protocols reduce coupling but can hide semantic requirements if too broad.

**Failure modes.** `Any` spreading through core code, `cast` used as validation, optional values unchecked, runtime `isinstance` used as a complete schema check, and suppressions without explanation.

**Offline practice.** Define types/protocols for task storage, clock, notification sender, and pagination cursor. For each, state what still needs runtime validation.

### 5. Logs, metrics, and traces answer different questions

**Contract.** Logs explain discrete events, metrics quantify trends/alerts, and traces connect latency across a request path. All need cardinality, retention, privacy, and sampling policy.

**Model answer.** “I emit structured logs with safe correlation IDs and outcome fields, metrics for rate/error/latency/saturation, and traces across meaningful boundaries. I avoid secrets and unbounded IDs as metric labels.”

**Trade-offs.** Detailed telemetry improves diagnosis but increases cost and data exposure. High-cardinality labels aid one-off lookup but can destabilize monitoring systems.

**Failure modes.** Logging tokens/PII, a metric label per user/request, success-only dashboards, no latency percentiles, tracing every payload, and missing deploy/version correlation.

**Offline practice.** For `POST /tasks`, define one log event, four metrics, trace spans, allowed attributes, redacted attributes, and an alert that points to a user-impacting symptom.

### 6. Coverage and quality gates need behavior-based thresholds

**Contract.** A quality gate combines tests, static analysis, formatting/linting, dependency checks, and review criteria appropriate to risk; it must be reproducible from declared tools.

**Model answer.** “I add a check only after pinning/configuring it and make failures actionable. Coverage guides missing tests, but I use contract and mutation/failure-path evidence rather than a vanity percentage.”

**Trade-offs.** Strict gates prevent drift but can block an urgent fix if adoption is abrupt. Ratcheting prevents new debt without pretending old code is fully analyzed.

**Failure modes.** CI uses undeclared global tools, local/CI version drift, line coverage with no assertions, forcing 100% on generated/boilerplate code, and ignoring flaky-test quarantine.

**Offline practice.** Propose a staged CI plan: current pytest first; then declared formatter/linter; then type-check a new module; then coverage/reporting. Mark each dependency/config file that would need to be added before it is runnable.

## Interview checkpoint

**Prompt:** “How do you know this service is safe to deploy?”

Answer with evidence layers: deterministic unit/API tests, adapter integration tests, static contracts, migration/release checks, observability and alerts, staged rollout, rollback/forward-fix plan, and incident feedback. Be explicit that this repository currently proves its pytest scope, not the absent production stack.
