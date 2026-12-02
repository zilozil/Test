"""Example tests for the Test repository."""


def add(a: int, b: int) -> int:
    return a + b


def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0


def test_add_types():
    assert isinstance(add(1, 2), int)
