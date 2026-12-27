"""Chapter 03 runnable example: dataclass invariants and immutable transitions."""

from python_mastery.core.study_plan import StudyPlan, StudyTask


def main() -> None:
    caller_owned_tasks = [StudyTask("Read dataclasses")]
    plan = StudyPlan.from_tasks(caller_owned_tasks)

    # Mutating the source list cannot alter the plan because from_tasks stores a tuple.
    caller_owned_tasks.append(StudyTask("This stays outside the plan"))
    updated = plan.add(StudyTask("Write tests"))

    print(f"original={plan.remaining_titles()}")
    print(f"updated={updated.remaining_titles()}")
    print(f"caller-list-size={len(caller_owned_tasks)}")


if __name__ == "__main__":
    main()
