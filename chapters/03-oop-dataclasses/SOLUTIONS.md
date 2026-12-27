# Solution Notes

Use frozen dataclasses for value-like data. Convert external mutable collections to tuples at construction. Return new plans for state transitions when immutability is the contract.
