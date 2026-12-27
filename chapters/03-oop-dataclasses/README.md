# Chapter 03: OOP and Dataclasses

Dataclasses reduce value-object boilerplate but do not replace invariants. `StudyTask` validates title in `__post_init__`. `StudyPlan` stores a tuple so caller list mutations cannot change the validated plan.

## Break/fix

Store the caller list directly. Append to that list after plan construction and observe the plan change without calling plan methods.
