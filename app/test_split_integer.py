import pytest

from app import split_integer


@pytest.mark.parametrize(
    "value, number_of_parts",
    [
        (8, 1),
        (6, 2),
        (17, 4),
        (32, 6),
        (1, 1),
        (5, 5),
        (100, 7),
        (10, 3),
    ],
)
def test_sum_of_parts_should_be_equal_to_value(
    value: int,
    number_of_parts: int,
) -> None:
    result = split_integer.split_integer(value, number_of_parts)
    assert sum(result) == value


@pytest.mark.parametrize(
    "value, number_of_parts",
    [
        (8, 1),
        (6, 2),
        (17, 4),
        (32, 6),
        (5, 5),
        (100, 7),
    ],
)
def test_should_return_exactly_number_of_parts_elements(
    value: int,
    number_of_parts: int,
) -> None:
    result = split_integer.split_integer(value, number_of_parts)
    assert len(result) == number_of_parts


@pytest.mark.parametrize(
    "value, number_of_parts",
    [
        (17, 4),
        (32, 6),
        (10, 3),
        (100, 7),
        (7, 6),
        (6, 2),
    ],
)
def test_difference_between_max_and_min_should_not_exceed_one(
    value: int,
    number_of_parts: int,
) -> None:
    result = split_integer.split_integer(value, number_of_parts)
    assert max(result) - min(result) <= 1


@pytest.mark.parametrize(
    "value, number_of_parts",
    [
        (17, 4),
        (32, 6),
        (10, 3),
        (100, 7),
    ],
)
def test_parts_should_be_sorted_ascending(
    value: int,
    number_of_parts: int,
) -> None:
    result = split_integer.split_integer(value, number_of_parts)
    assert result == sorted(result)


def test_should_return_value_itself_when_one_part() -> None:
    assert split_integer.split_integer(8, 1) == [8]


def test_should_split_evenly_when_value_divisible_by_parts() -> None:
    assert split_integer.split_integer(6, 2) == [3, 3]


def test_should_return_all_ones_when_value_equals_number_of_parts() -> None:
    assert split_integer.split_integer(5, 5) == [1, 1, 1, 1, 1]


def test_should_put_larger_parts_at_the_end() -> None:
    assert split_integer.split_integer(17, 4) == [4, 4, 4, 5]
    assert split_integer.split_integer(32, 6) == [5, 5, 5, 5, 6, 6]
