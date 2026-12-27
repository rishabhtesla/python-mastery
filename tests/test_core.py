from decimal import Decimal

import pytest

from python_mastery.core.money import Money
from python_mastery.core.repositories import InMemoryTaskRepository, persist_and_lookup
from python_mastery.core.study_plan import StudyPlan, StudyTask


def test_money_uses_decimal_and_returns_new_immutable_values() -> None:
    original = Money.from_text("10.00")
    discounted = original.percentage_discount(Decimal("0.10"))

    assert original.amount == Decimal("10.00")
    assert discounted.amount == Decimal("9.0000")
    assert original.add(Money.from_text("2.50")).amount == Decimal("12.50")


def test_money_rejects_invalid_rate() -> None:
    with pytest.raises(ValueError, match="rate"):
        Money.from_text("10").percentage_discount(Decimal("1.1"))


def test_study_plan_copies_caller_list_and_returns_new_plan() -> None:
    source = [StudyTask("Read invariants")]
    plan = StudyPlan.from_tasks(source)
    source.append(StudyTask("Mutate caller list"))

    updated = plan.add(StudyTask("Write tests", completed=True))

    assert plan.remaining_titles() == ("Read invariants",)
    assert updated.remaining_titles() == ("Read invariants",)


def test_protocol_based_repository_needs_no_common_base_class() -> None:
    repository = InMemoryTaskRepository()
    task = StudyTask("Practice Python")

    assert persist_and_lookup(repository, task) == task
