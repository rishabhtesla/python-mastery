# Chapter 09: SQLite Persistence

SQLite provides a lightweight relational boundary for local learning. The repository opens a connection scope per operation, uses transaction context managers and passes SQL values as parameters. Parameterization prevents data from becoming executable SQL syntax.

## Break/fix

Build SQL through string interpolation using a title containing quotes. Compare failure/injection risk with parameterized `?` placeholders.
