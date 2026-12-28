# Advanced Module 02: Data Structures, I/O, and Security

> **Status:** Written offline guide. It extends the ideas in Chapters 04, 05, 08, and 09 without adding an external service or dependency.
>
> **Local boundary:** The SQLite repository is runnable in [Chapter 09](../../chapters/09-sqlite-persistence/README.md). This guide does not add a filesystem, network, archive, or security lab.

## Module contract

Choose Python data structures from workload and ownership constraints. Process text/bytes and files safely. Treat serialized input, paths, and resource limits as trust boundaries.

## Bite-sized lessons

### 1. Choose collections by operation and semantics

**Contract.** Select `list`, `tuple`, `dict`, `set`, `deque`, `heapq`, or an iterator based on ordering, mutation, lookup, memory, and concurrency needs.

**Model answer.** “I start with operations and ownership, not an abstract O(1) slogan. A `dict`/`set` provides expected lookup; `deque` provides endpoint operations; `heapq` exposes only the smallest item; a generator avoids materializing the whole input.”

**Trade-offs.** A list is cache-friendly and ordered but front removal is linear. A set drops order/duplicates as a semantic choice. A heap is not fully sorted. A tuple protects the outer container but not nested mutable members.

**Failure modes.** Mutating a key after insertion, assuming set order as a public contract, using list `pop(0)` for a queue, sorting a heap before every peek, and materializing unbounded input.

**Offline practice.** Pick structures for: last 100 audit events, FIFO work, top 20 slow requests, immutable request tags, and membership of revoked token IDs. State one rejected alternative for each.

### 2. Understand cost without promising more than the runtime offers

**Contract.** Complexity is a useful model, but actual latency includes hash collisions, resizing, allocation, cache behavior, I/O, and contention.

**Model answer.** “I use expected complexity to choose a representation, then profile the real workload. I do not promise constant latency for a dict or infer production capacity from a microbenchmark.”

**Trade-offs.** Preallocation and batching can reduce allocations; they can also retain memory or delay errors. Sorting once can beat repeated heap operations when all input is already present.

**Failure modes.** Benchmarking with unrealistic data, timing logging/debug builds, ignoring garbage collection and warmup, and optimizing before a measured bottleneck.

**Offline practice.** For a function that parses one million rows, list the maximum live objects in a list-based design and a streaming design. Identify the metric that would decide between them.

### 3. Text, bytes, encodings, and protocol boundaries

**Contract.** Text is Unicode `str`; bytes are octets. Decode bytes at the input boundary with a declared encoding and encode text at an output boundary.

**Model answer.** “I keep domain values as text and binary payloads as bytes. I decode once with a documented encoding and error policy, rather than mixing implicit defaults through the pipeline.”

**Trade-offs.** Strict decoding detects corrupt input early. Replacement avoids a hard failure but can corrupt identifiers or signatures. Normalization may aid comparison but changes semantics and needs a product decision.

**Failure modes.** Platform-default encoding, splitting bytes in the middle of multibyte characters, confusing character count with byte length, and logging raw untrusted binary/text without size limits.

**Offline practice.** Define an upload contract that names max byte size, content type validation, decoded text encoding, normalization policy, and error response. Explain why file extension is not enough.

### 4. Files and atomicity

**Contract.** A write must define whether readers see old content, partial content, or a new complete version. Resource closing must happen even on exceptions.

**Model answer.** “For replace-style writes on one filesystem, I write to a controlled temporary file, flush as required by the durability contract, validate it, and atomically replace. I use context managers and restrict paths to an approved root.”

**Trade-offs.** Atomic replace helps visibility but does not alone promise durability after power loss or coordination across hosts. Streaming reduces memory but needs partial-failure cleanup.

**Failure modes.** Path traversal through user names, time-of-check/time-of-use races, symlink surprises, partial output mistaken for success, unbounded reads, and permissions inherited too broadly.

**Offline practice.** Sketch a safe report-export flow with a server-generated name, approved directory, temporary write, size limit, cleanup, and a metadata record. Mark which guarantees require filesystem/platform verification.

### 5. Serialization is a security boundary

**Contract.** Only parse formats whose grammar and semantics you intend to accept. Validate data into a domain model after parsing.

**Model answer.** “I use JSON or another data-only format for untrusted interchange, enforce size/depth/schema limits, and validate into a typed domain object. I never unpickle untrusted bytes because deserialization can execute behavior.”

**Trade-offs.** Rich object serialization is convenient for trusted internal snapshots, but increases compatibility and code-execution risk. Schema validation costs work but gives stable client errors.

**Failure modes.** `pickle` on network/user input, archive extraction with `../` paths or decompression bombs, trusting claimed MIME type, and accepting unknown fields without a compatibility policy.

**Offline practice.** Compare trusted local cache serialization with public API request parsing. List format, limits, validation, authorization, and versioning for both.

### 6. Secrets, logs, and error messages

**Contract.** Credentials, tokens, personal data, and internal topology need explicit classification and redaction before logs, errors, metrics labels, or traces.

**Model answer.** “I keep secrets out of source and logs, pass them through an approved configuration boundary, redact structured fields, and give clients stable errors while retaining safe diagnostic context internally.”

**Trade-offs.** Detailed logs accelerate debugging but raise exposure and retention cost. Hashing can support correlation but is not automatically anonymization.

**Failure modes.** Logging authorization headers, embedding passwords in URLs, returning stack traces to callers, secrets in test fixtures or shell history, and unbounded high-cardinality metric labels.

**Offline practice.** Redact a hypothetical request log containing email, bearer token, task title, request ID, and exception. Explain which fields may be retained and why.

## Interview checkpoint

**Prompt:** “How would you make a file-import endpoint safe?”

A strong answer covers authentication/authorization, content and size limits, streaming, encoding, parser choice, path isolation, antivirus or asynchronous scanning boundaries where applicable, atomic persistence, idempotency, observability without secrets, and cleanup. A local parser test does not demonstrate a cloud object-store or malware-scanning guarantee.
