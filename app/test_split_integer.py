import pytest
from app.split_integer import split_integer


@pytest.mark.parametrize(
    "value, parts, expected",
    [
        (8, 1, [8]),
        (6, 1, [6]),
        (32, 1, [32]),
    ],
)
def test_sum_of_the_parts_should_be_equal_to_value(
        value: int,
        parts: int,
        expected: list[int]) \
        -> None:
    result = split_integer(value, parts)
    assert sum(result) == value
    assert len(result) == parts
    assert max(result) - min(result) <= 1
    assert result == expected


@pytest.mark.parametrize(
    "value, parts, expected",
    [
        (5, 2, [2, 3]),
        (9, 4, [2, 2, 2, 3]),
        (12, 5, [2, 2, 2, 3, 3]),
        (8, 3, [2, 3, 3]),
        (10, 4, [2, 2, 3, 3]),
        (11, 4, [2, 3, 3, 3]),
        (20, 6, [3, 3, 3, 3, 4, 4]),
        (6, 2, [3, 3]),
        (7, 3, [2, 2, 3]),
        (17, 4, [4, 4, 4, 5]),
        (1, 2, [0, 1]),
        (2, 3, [0, 1, 1]),
        (3, 6, [0, 0, 0, 1, 1, 1]),
        (4, 6, [0, 0, 1, 1, 1, 1]),
        (32, 6, [5, 5, 5, 5, 6, 6]),
    ],
)
def test_split_on_different_parts(value: int,
                                  parts: int,
                                  expected: list[int]) -> None:
    result = split_integer(value, parts)
    assert result == expected
    assert len(result) == parts
    assert sum(result) == value
    assert result == sorted(result)
    assert max(result) - min(result) <= 1


@pytest.mark.parametrize(
    "value, parts, expected",
    [
        (8, 1, [8]),
        (6, 1, [6]),
        (32, 1, [32])
    ],
)
def test_should_return_part_equals_to_value_when_split_into_one_part(
        value: int,
        parts: int,
        expected: list[int])\
        -> None:
    result = split_integer(value, parts)
    assert result == expected


@pytest.mark.parametrize(
    "value, parts,  expected",
    [
        (6, 2, [3, 3]),
        (7, 3, [2, 2, 3]),
        (17, 4, [4, 4, 4, 5]),
    ],
)
def test_parts_should_be_sorted_when_they_are_not_equal(
        value: int,
        parts: int,
        expected: list[int]) -> None:
    result = split_integer(value, parts)
    assert result == sorted(result)
    assert result == expected
    assert len(result) == parts
    assert sum(result) == value
    assert max(result) - min(result) <= 1


@pytest.mark.parametrize(
    "value, parts, expected",
    [
        (1, 3, [0, 0, 1]),
        (2, 5, [0, 0, 0, 1, 1]),
        (4, 6, [0, 0, 1, 1, 1, 1]),
        (3, 6, [0, 0, 0, 1, 1, 1])]
)
def test_should_add_zeros_when_value_is_less_than_number_of_parts(
        value: int,
        parts: int,
        expected: list[int]) -> None:
    result = split_integer(value, parts)
    assert result == expected
