# Advanced Module 01: Execution and Object Model

> **Status:** Written offline guide. No new runnable chapter or implementation is added.
>
> **Version baseline:** Python 3.12+ as declared by this repository. Avoid assuming newer interpreter features in a 3.12 codebase.

## Module contract

Explain how Python executes imports and calls, how names bind to objects, how attribute lookup works, and where object lifetime/mutation risks become observable. Connect each point to the runnable foundations: [Chapter 01](../../chapters/01-data-model-and-types/README.md), [Chapter 03](../../chapters/03-oop-dataclasses/README.md), [Chapter 05](../../chapters/05-decorators-context-managers/README.md), and [Chapter 06](../../chapters/06-typing-protocols/README.md).

## Bite-sized lessons

### 1. Imports execute code once per interpreter module cache

**Contract.** Importing a module finds it, creates a module object, executes top-level code, and stores it in `sys.modules`; later imports normally reuse that object.

**Model answer.** “An import is executable initialization, not just a header. I keep top-level work cheap and side-effect free where possible, put command behavior behind `if __name__ == "__main__"`, and make dependencies explicit so tests can substitute them.”

**Trade-off.** Import-time configuration can fail fast, but it makes tests, reloads, command tools, and startup ordering harder. Lazy initialization postpones work but needs an explicit lifecycle and error surface.

**Failure modes.** Circular imports expose partially initialized modules. Mutable module globals leak state across tests. Importing a web app can open connections or read unavailable environment state before tests override anything.

**Offline practice.** Draw a two-module circular import and identify which name is unavailable during partial execution. Then sketch a dependency factory that delays construction until application startup.

### 2. Names bind; assignment does not copy objects

**Contract.** A variable, attribute, container slot, and closure cell refer to objects. Mutating an object is visible through every alias; rebinding one name is not.

**Model answer.** “I first distinguish rebinding from mutation. For an externally visible value, I choose immutable structures or copy at the ownership boundary, as `StudyPlan` does with a tuple.”

**Trade-off.** Copying protects invariants but costs time and memory. Sharing is efficient but requires an ownership and synchronization story.

**Failure modes.** Mutable default arguments retain state across calls. Shallow copies retain nested aliases. A frozen dataclass prevents attribute rebinding but not mutation inside an embedded mutable object.

**Offline practice.** For a nested list, predict the effect of `copy.copy`, `copy.deepcopy`, tuple conversion, and an immutable domain model. State which one preserves an API’s intended ownership contract.

### 3. Function calls, defaults, closures, and late binding

**Contract.** Default values are evaluated when the function is defined. Closures capture cells, and a loop-created callback commonly observes the final loop value unless a value is bound deliberately.

**Model answer.** “Defaults are definition-time state, so I use `None` and construct a new mutable value in the function body. For callbacks in loops, I bind the current value through a default argument or a small factory.”

**Trade-off.** Closure-based configuration is compact; a named callable object or dataclass makes state, typing, and test injection clearer.

**Failure modes.** Shared default list/dict, late-bound loop variables, accidentally retaining a large object graph in a closure, and decorators that hide metadata without `functools.wraps`.

**Offline practice.** Explain why three callbacks made in a loop can all return the same final index. Rewrite the design conceptually with a factory, then say which version is easier to type and test.

### 4. Attribute lookup, descriptors, and method binding

**Contract.** Instance attribute access follows the type’s lookup rules, instance dictionary, class attributes, and descriptor protocol. Functions stored on a class become bound methods when accessed through an instance.

**Model answer.** “A class attribute can become accidental shared mutable state. I use instance fields for per-object state, `@property` only for a real invariant boundary, and descriptors/framework magic only when their lookup behavior is documented.”

**Trade-off.** Properties preserve a stable public API while adding validation. Direct public fields are simpler but make later invariant enforcement a breaking change. Framework descriptors can remove boilerplate but obscure execution.

**Failure modes.** Mutable class-level collection shared by all instances; overriding `__getattribute__` without delegating safely; property setter recursion; confusing `@staticmethod`, `@classmethod`, and instance method responsibilities.

**Offline practice.** Draw where `obj.method` is found and why it receives `obj`. Then identify whether a cache belongs on an instance, class, module, or injected service.

### 5. Equality, hashing, ordering, and dictionary safety

**Contract.** Equal objects must have equal hashes while used as hash keys. A key’s fields that influence equality/hash must remain stable during its membership in a dict or set.

**Model answer.** “I make value objects immutable when they are keys. If identity rather than value equality matters, I preserve object identity and do not casually implement value-based equality.”

**Trade-off.** Value semantics make tests and deduplication natural. Identity semantics preserve entity lifecycle and aliases. Custom ordering should encode a domain rule, not an incidental implementation detail.

**Failure modes.** Hashing a mutable object then changing it, inconsistent `__eq__`/`__hash__`, `float('nan')` expectations, and using an object’s display string as a stable identifier.

**Offline practice.** Decide whether a `Money`, `Task`, cache entry, and database row should use value or identity semantics. Justify the answer in terms of mutation and lifecycle.

### 6. Reference counting, cycles, finalization, and resource ownership

**Contract.** CPython commonly reclaims unreachable reference-count-zero objects promptly, but language-level code must not depend on destructor timing. Cycles and external resources need explicit cleanup.

**Model answer.** “I use `with`, `try/finally`, and explicit close/async-close APIs for resources. Garbage collection is a safety net for memory, not a transaction or socket lifecycle contract.”

**Trade-off.** Deterministic context managers make cleanup visible. Finalizers reduce some accidental leaks but have uncertain timing and problematic interpreter-shutdown ordering.

**Failure modes.** Relying on `__del__` to flush data, object cycles containing finalizers, leaked file/socket handles, and cancelling asynchronous work without `finally` cleanup.

**Offline practice.** For a file, transaction, background task, and lock, write the explicit acquisition and release boundary. Name what happens if the body raises or is cancelled.

## Interview checkpoint

**Prompt:** “Why did a configuration change appear in one test but not another?”

A strong answer checks import caching and module globals, fixture scope, environment read timing, dependency injection, and mutation aliases. It does not start by blaming Python’s garbage collector or add arbitrary sleeps.

**Self-test:** Explain import side effects, mutable defaults, descriptor-backed methods, and hash stability in two minutes without using an interpreter.
