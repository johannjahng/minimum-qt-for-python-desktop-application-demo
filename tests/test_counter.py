import pytest

from minimum_qt_for_python_desktop_application_demo.models import Counter, CounterLimitError


def test_starts_at_zero() -> None:
    assert Counter(limit=3).value == 0


def test_increment_until_limit() -> None:
    counter = Counter(limit=2)
    counter.increment()
    counter.increment()
    assert counter.value == 2
    assert counter.is_at_limit
    with pytest.raises(CounterLimitError):
        counter.increment()
    assert counter.value == 2


def test_reset() -> None:
    counter = Counter(limit=2)
    counter.increment()
    counter.reset()
    assert counter.value == 0


def test_rejects_negative_limit() -> None:
    with pytest.raises(ValueError):
        Counter(limit=-1)
