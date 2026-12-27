# Chapter 01: Data Model, Values and Mutability

Python names bind to objects. Assignment copies a reference, not the object. Mutable aliases such as lists can therefore create accidental shared state. `Money` uses a frozen dataclass and `Decimal` to make monetary values immutable and avoid binary floating-point surprises.

## Break/fix

Use `float(0.1) + float(0.2)` for money and compare with Decimal. Then replace frozen Money with a mutable object and show why a cached value can change unexpectedly.
