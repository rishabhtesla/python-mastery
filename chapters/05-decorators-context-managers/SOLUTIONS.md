# Solution Notes

Decorators should preserve metadata with `functools.wraps`. Context cleanup belongs in `finally`; cleanup must execute on both normal and exceptional paths.
