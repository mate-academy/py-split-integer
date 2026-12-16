
import pytest

from app import split_integer


@pytest.mark.parametrize(
    "value,splits",
    [
        (32, 4),
        (12, 3),
        (6, 2),
        (17, 4),
        (32, 6),
        (2, 5),
        (1, 10),
    ]
)
def test_should_split_value_into_balanced_parts(
    value: int, splits: int
) -> None:
    result = split_integer.split_integer(value, splits)

    assert len(result) == splits
    assert all(isinstance(part, int) for part in result)
    assert (
        max(result) - min(result) <= 1
    ), "value should be split into equal parts"


@pytest.mark.parametrize(
    "value,splits,expect",
    [
        (8, 1, [8]),
        (1, 1, [1]),
    ]
)
def test_should_return_part_equals_to_value_when_split_into_one_part(
    value: int, splits: int, expect: list
) -> None:
    assert (
        split_integer.split_integer(value, splits) == expect
    ), (
        "test should return single part equal to value when "
        "split into one part"
    )


@pytest.mark.parametrize(
    "value,splits",
    [
        (17, 4),
        (32, 6),
        (2, 5),
        (1, 10),
    ]
)
def test_parts_should_be_sorted_when_they_are_not_equal(
    value: int, splits: int
) -> None:
    result = split_integer.split_integer(value, splits)
    assert (
        result == sorted(result)
    ), "parts should be sorted"


@pytest.mark.parametrize(
    "value,splits,expect",
    [
        (2, 5, [0, 0, 0, 1, 1]),
        (1, 3, [0, 0, 1]),
        (3, 5, [0, 0, 1, 1, 1]),
    ]
)
def test_should_add_zeros_when_value_is_less_than_number_of_parts(
    value: int, splits: int, expect: list
) -> None:
    assert (
        split_integer.split_integer(value, splits) == expect
    ), "split_integer should use zeros when value is less than number of parts"


@pytest.mark.parametrize(
    "value,splits,expect",
    [
        (6, 2, [3, 3]),
        (17, 4, [4, 4, 4, 5]),
        (32, 6, [5, 5, 5, 5, 6, 6]),
    ]
)
def test_should_return_expected_parts(
    value: int, splits: int, expect: list
) -> None:
    assert split_integer.split_integer(value, splits) == expect
