import pytest

from app import split_integer


@pytest.mark.parametrize(
    "value, number_of_parts",
    [(8, 1), (6, 2), (17, 4), (32, 6), (1, 5), (100, 7)],
)
def test_sum_of_parts_should_be_equal_to_value(
        value: int,
        number_of_parts: int
) -> None:
    assert sum(split_integer.split_integer(value, number_of_parts)) == value


@pytest.mark.parametrize(
    "value, number_of_parts",
    [(8, 1), (6, 2), (17, 4), (32, 6), (1, 5), (100, 7)],
)
def test_should_return_exactly_number_of_parts_elements(
        value: int,
        number_of_parts: int
) -> None:
    parts = split_integer.split_integer(value, number_of_parts)
    assert len(parts) == number_of_parts


@pytest.mark.parametrize(
    "value, number_of_parts",
    [(8, 1), (6, 2), (17, 4), (32, 6), (1, 5), (100, 7)],
)
def test_difference_between_max_and_min_should_be_not_greater_than_one(
        value: int,
        number_of_parts: int
) -> None:
    parts = split_integer.split_integer(value, number_of_parts)
    assert max(parts) - min(parts) <= 1


@pytest.mark.parametrize(
    "value, number_of_parts",
    [(17, 4), (32, 6), (5, 3), (100, 7)],
)
def test_parts_should_be_sorted_ascending(
        value: int,
        number_of_parts: int
) -> None:
    parts = split_integer.split_integer(value, number_of_parts)
    assert parts == sorted(parts)


def test_should_return_value_when_split_into_one_part() -> None:
    assert split_integer.split_integer(8, 1) == [8]


def test_should_split_equally_when_value_is_divisible_by_parts() -> None:
    assert split_integer.split_integer(6, 2) == [3, 3]


def test_should_return_ones_when_value_equals_number_of_parts() -> None:
    assert split_integer.split_integer(4, 4) == [1, 1, 1, 1]


def test_should_add_zeros_when_value_is_less_than_number_of_parts() -> None:
    assert split_integer.split_integer(1, 4) == [0, 0, 0, 1]


def test_should_put_larger_parts_at_the_end_when_not_divisible() -> None:
    assert split_integer.split_integer(17, 4) == [4, 4, 4, 5]
    assert split_integer.split_integer(32, 6) == [5, 5, 5, 5, 6, 6]
