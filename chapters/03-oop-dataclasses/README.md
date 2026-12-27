# Chapter 03: OOP and Dataclasses

## Runnable code

- [Chapter example](code/example.py)
- [Study plan implementation](../../src/python_mastery/core/study_plan.py)
- [Tests](../../tests/test_core.py)

```bash
../../scripts/run-chapter 03-oop-dataclasses
```

Dataclasses reduce value-object boilerplate but do not replace invariants. `StudyTask` validates title in `__post_init__`. `StudyPlan` stores a tuple so caller list mutations cannot change the validated plan.

## Break/fix

Store the caller list directly. Append to that list after plan construction and observe the plan change without calling plan methods.
