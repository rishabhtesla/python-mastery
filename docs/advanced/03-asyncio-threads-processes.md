# Advanced Module 03: Asyncio, Threads, and Processes

> **Status:** Written offline guide. [Chapter 07](../../chapters/07-asyncio-concurrency/README.md) remains the runnable introduction to `asyncio.gather`.
>
> **Version baseline:** Python 3.12+. `asyncio.TaskGroup` and exception groups are available on this baseline; use the runtime declared by [pyproject.toml](../../pyproject.toml), not a newer feature by assumption.

## Module contract

Choose a concurrency model based on blocking behavior, CPU work, state ownership, cancellation, and deployment topology. Explain what a local test proves and what it cannot prove.

## Bite-sized lessons

### 1. Asyncio is cooperative I/O concurrency

**Contract.** One event-loop thread switches tasks only at awaitable suspension points. A coroutine that performs CPU work or synchronous blocking work prevents other tasks from progressing.

**Model answer.** “I use asyncio for independently waiting I/O. I create tasks deliberately, bound concurrency, propagate cancellation, and move blocking or CPU work away from the event loop.”

**Trade-offs.** Async composition can improve latency for many waits but complicates cancellation and context. A simple synchronous path is often clearer for low concurrency or blocking libraries.

**Failure modes.** Calling blocking database/HTTP/file APIs in an async endpoint, unbounded `gather`, fire-and-forget tasks with lost exceptions, and treating a coroutine object as a running task.

**Offline practice.** Draw five outbound calls with a concurrency limit of two. Mark task creation, timeout scope, cancellation propagation, and the result policy if one call fails.

### 2. Structured concurrency and cancellation are control flow

**Contract.** A parent task owns child lifetime. Cancellation raises `CancelledError` at await points and cleanup must run in `finally`; it should usually be propagated after cleanup.

**Model answer.** “I use `TaskGroup` when child tasks share an operation’s lifetime. If one child fails, I decide whether sibling cancellation is correct, clean up in `finally`, and expose a stable operation-level error.”

**Trade-offs.** A task group gives coherent failure/lifetime management. Independent background work needs a durable queue or supervisor, not an orphan task tied to a request loop.

**Failure modes.** Swallowing cancellation, shielding everything, forgetting cleanup around acquired resources, and treating an exception group as one arbitrary child failure.

**Offline practice.** Sketch an order-total operation that fetches tax and shipping. Decide whether failure of one cancels the other, what cleanup exists, and what clients receive.

### 3. Timeouts, retries, and backpressure need one budget

**Contract.** An operation has a deadline and bounded work. Retries consume the same overall budget and must be safe under idempotency policy.

**Model answer.** “I place a timeout around the business operation, limit in-flight work with a semaphore/queue, and retry only transient/idempotent operations with jitter and a bounded budget.”

**Trade-offs.** Retrying improves transient success but amplifies outages. Queues smooth bursts but add delay and a durability/ordering contract.

**Failure modes.** Per-attempt timeout exceeding request deadline, retrying non-idempotent writes, global semaphore starvation, and no queue limit during an upstream outage.

**Offline practice.** Calculate a 2-second request budget with one initial attempt, exponential backoff, and one retry. State when you return an error rather than wait.

### 4. Threads address blocking integration, not shared-state safety

**Contract.** Threads can overlap waiting work and integrate blocking libraries. The GIL does not remove race conditions around multi-step shared state and does not make external side effects atomic.

**Model answer.** “I use a thread when a required blocking library cannot be replaced or when blocking I/O needs isolation. I keep shared mutable state small, use locks or queues around invariants, and do not use threads as a default CPU-scale strategy.”

**Trade-offs.** Threads avoid process serialization and can share memory, but require synchronization. `asyncio.to_thread` helps preserve an async boundary but still needs bounded work and cancellation expectations.

**Failure modes.** Holding a lock around slow I/O, assuming a `dict` makes a compound read-modify-write safe, thread-unsafe client libraries, and unbounded thread pools.

**Offline practice.** Describe a cache get-or-load operation. Identify why a concurrent dict alone permits duplicate loads and what lock/single-flight strategy changes.

### 5. Processes isolate CPU work and memory state

**Contract.** A process has separate memory. Arguments/results cross a serialization boundary, worker functions need importable definitions under spawn-style startup, and cancellation/cleanup are message protocols.

**Model answer.** “For CPU-bound work I use a bounded process pool or a durable worker system, pass serializable jobs, return serializable results, and make the job idempotent because a worker can die after producing an external effect.”

**Trade-offs.** Processes can use multiple cores and isolate faults, but add startup, serialization, memory, observability, and deployment complexity. They do not make database/API effects transactional.

**Failure modes.** Defining worker targets only in local scope, passing unpicklable resources, copying huge data, relying on inherited connections, and no cancellation or result timeout policy.

**Offline practice.** Partition image thumbnail generation into request validation, durable job record, worker payload, object storage result, retry policy, and client status endpoint. Mark what is not proven by a local pool test.

### 6. Context and observability cross boundaries deliberately

**Contract.** Request IDs, user context, and tracing information must be propagated intentionally across tasks, threads, processes, and queues without placing secrets in logs.

**Model answer.** “I attach a correlation ID at the ingress boundary, use context-aware logging in the process, and include safe identifiers in queued job metadata. Cross-process propagation is explicit data, not an implicit global.”

**Trade-offs.** More context improves diagnosis but increases privacy and cardinality risk. A queue message should carry only what a worker needs.

**Failure modes.** Context leakage between requests, copying bearer tokens into jobs/logs, assuming thread-local behavior applies to coroutines, and losing parent/child error linkage.

**Offline practice.** Trace one request through an API task, a thread-bound legacy call, and a background job. List the safe fields that follow it.

## Local lab status

The repository has no advanced cancellation race suite, thread pool, process pool, external queue, or distributed worker. You may write scratch experiments with the Python standard library, but do not represent them as proof of production throughput, cloud scheduling, or multi-instance behavior.

## Interview checkpoint

**Prompt:** “Why is the async endpoint slow under load?”

Start by locating blocking work, unbounded concurrency, connection-pool limits, CPU saturation, and downstream latency. Propose instrumentation and a bounded remediation. Do not answer “make everything async” without identifying the actual wait, ownership, and cancellation contracts.
