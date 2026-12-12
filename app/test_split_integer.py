import copy
import pytest

from app.split_integer import split_integer


@pytest.mark.parametrize(
    "value, parts",
    [
        (32, 6),
        (40, 8)
    ]
)
def test_sum_of_the_parts_should_be_equal_to_value(
        value: int,
        parts: int
) -> None:
    assert (
        sum(split_integer(value, parts)) == value
        and len(split_integer(value, parts)) == parts
    ), f"Sum not equal to {value} in case of {parts} parts."


@pytest.mark.parametrize(
    "value, parts",
    [
        (32, 8),
        (35, 7)
    ]
)
def test_should_split_into_equal_parts_when_value_divisible_by_parts(
        value: int,
        parts: int
) -> None:
    result = split_integer(value, parts)
    assert (
        result == [result[0]] * len(result)
    ), (f"The {parts} parts are not equal for {value} value")


@pytest.mark.parametrize(
    "value, parts",
    [
        (32, 1),
        (35, 1)
    ]
)
def test_should_return_part_equals_to_value_when_split_into_one_part(
        value: int,
        parts: int
) -> None:
    assert (
        len(split_integer(value, parts)) == 1
        and split_integer(value, parts)[0] == value
    ), (f"The part value is not equal to {value}")


@pytest.mark.parametrize(
    "value, parts",
    [
        (32, 6),
        (35, 6)
    ]
)
def test_parts_should_be_sorted_when_they_are_not_equal(
        value: int,
        parts: int
) -> None:
    result = split_integer(value, parts)
    assert (
        result == sorted(copy.deepcopy(result))
        and result[-1] - result[0] <= 1
    ), (f"The {parts} parts are not sorted for {value} value.")


@pytest.mark.parametrize(
    "value, parts",
    [
        (32, 35)
    ]
)
def test_should_add_zeros_when_value_is_less_than_number_of_parts(
        value: int,
        parts: int
) -> None:
    result = split_integer(value, parts)
    nr_zeros = max(parts - value, 0)
    assert (
        all([result[i] == 0 for i in range(nr_zeros)])
    ), (f"All zeros are not added for {parts} parts and {value} value.")
