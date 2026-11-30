import pytest

from calculator import calculate


@pytest.mark.parametrize(
    ("left", "operator", "right", "expected"),
    [
        (3, "+", 2, 5),
        (3, "-", 2, 1),
        (3, "*", 2, 6),
        (6, "/", 2, 3),
    ],
)
def test_calculate_supports_basic_operations(left, operator, right, expected):
    assert calculate(left, operator, right) == expected


def test_calculate_rejects_division_by_zero():
    with pytest.raises(ZeroDivisionError, match="Cannot divide by zero"):
        calculate(3, "/", 0)


def test_calculate_rejects_unknown_operators():
    with pytest.raises(ValueError, match="Unsupported operator"):
        calculate(3, "%", 2)
