import pytest

from app.split_integer import split_integer


@pytest.mark.parametrize(
    "value,number_of_parts,expected",
    [
        (8, 1, [8]),
        (6, 2, [3, 3]),
        (17, 4, [4, 4, 4, 5]),
        (32, 6, [5, 5, 5, 5, 6, 6]),
    ],
)
def test_should_return_expected_parts_for_readme_examples(
    value: int,
    number_of_parts: int,
    expected: list,
) -> None:
    assert split_integer(value, number_of_parts) == expected


@pytest.mark.parametrize(
    "value,number_of_parts",
    [(1, 1), (7, 3), (17, 4), (32, 6), (3, 5), (10**9, 7)],
)
def test_sum_of_the_parts_should_be_equal_to_value(
    value: int,
    number_of_parts: int,
) -> None:
    assert sum(split_integer(value, number_of_parts)) == value


@pytest.mark.parametrize(
    "value,number_of_parts,expected",
    [
        (6, 2, [3, 3]),
        (20, 5, [4, 4, 4, 4, 4]),
        (5, 5, [1, 1, 1, 1, 1]),
    ],
)
def test_should_split_into_equal_parts_when_value_divisible_by_parts(
    value: int,
    number_of_parts: int,
    expected: list,
) -> None:
    assert split_integer(value, number_of_parts) == expected


@pytest.mark.parametrize("value", [1, 8, 10**9])
def test_should_return_part_equals_to_value_when_split_into_one_part(
    value: int,
) -> None:
    assert split_integer(value, 1) == [value]


@pytest.mark.parametrize(
    "value,number_of_parts,expected",
    [
        (7, 2, [3, 4]),
        (11, 3, [3, 4, 4]),
        (19, 5, [3, 4, 4, 4, 4]),
    ],
)
def test_parts_should_be_sorted_when_they_are_not_equal(
    value: int,
    number_of_parts: int,
    expected: list,
) -> None:
    assert split_integer(value, number_of_parts) == expected


@pytest.mark.parametrize(
    "value,number_of_parts,expected",
    [
        (1, 2, [0, 1]),
        (3, 5, [0, 0, 1, 1, 1]),
    ],
)
def test_should_add_zeros_when_value_is_less_than_number_of_parts(
    value: int,
    number_of_parts: int,
    expected: list,
) -> None:
    assert split_integer(value, number_of_parts) == expected
