import pytest

from app.split_integer import split_integer


@pytest.mark.parametrize(
    "value, parts",
    [
        (8, 1),
        (6, 2),
        (17, 4),
        (32, 6)
    ]
)
def test_sum_of_the_parts_should_be_equal_to_value(
        value: int,
        parts: int
) -> None:
    result = split_integer(value, parts)
    assert (
        sum(result) == value
    ), f"Sum for value {value} and {parts} parts must be equal to {value}."
    assert (
        len(result) == parts
    ), f"Result for value {value} and {parts} parts must have {parts} parts."


@pytest.mark.parametrize(
    "value, parts, expected",
    [
        (6, 2, [3, 3]),
        (32, 8, [4, 4, 4, 4, 4, 4, 4, 4]),
        (35, 7, [5, 5, 5, 5, 5, 5, 5])
    ]
)
def test_should_split_into_equal_parts_when_value_divisible_by_parts(
        value: int,
        parts: int,
        expected: list[int]
) -> None:
    result = split_integer(value, parts)
    assert (
        result == expected
    ), (f"The {parts} parts are not equal to {expected[0]} for {value} value")


@pytest.mark.parametrize(
    "value",
    [
        (8),
        (35)
    ]
)
def test_should_return_part_equals_to_value_when_split_into_one_part(
        value: int
) -> None:
    result = split_integer(value, 1)
    assert (
        result == [value]
    ), (f"The part value is not equal to {value}")


@pytest.mark.parametrize(
    "value, parts, expected",
    [
        (32, 6, [5, 5, 5, 5, 6, 6]),
        (35, 6, [5, 6, 6, 6, 6, 6])
    ]
)
def test_parts_should_be_sorted_when_they_are_not_equal(
        value: int,
        parts: int,
        expected: int
) -> None:
    assert (
        split_integer(value, parts) == expected
    ), (f"For {value} value and {parts} parts, parts are not sorted.")


@pytest.mark.parametrize(
    "value, parts, expected",
    [
        (8, 10, [0, 0, 1, 1, 1, 1, 1, 1, 1, 1]),
        (5, 8, [0, 0, 0, 1, 1, 1, 1, 1])
    ]
)
def test_should_add_zeros_when_value_is_less_than_number_of_parts(
        value: int,
        parts: int,
        expected: list[int]
) -> None:
    assert (
        split_integer(value, parts) == expected
    ), (f"For value {value} and {parts} parts, "
        + f"there are not {value % parts} zero added.")
