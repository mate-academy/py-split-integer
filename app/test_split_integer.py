from app.split_integer import split_integer


def test_sum_of_the_parts_should_be_equal_to_value() -> None:
    value = 8
    assert sum(split_integer(value, 1)) == value


def test_should_split_into_equal_parts_when_value_divisible_by_parts() -> None:
    assert split_integer(8, 4) == [2, 2, 2, 2]


def test_should_return_part_equals_to_value_when_split_into_one_part() -> None:
    value, number_of_parts = 8, 1
    assert split_integer(value, number_of_parts) == [value]


def test_parts_should_be_sorted_when_they_are_not_equal() -> None:
    result = split_integer(18, 4)
    assert result == sorted(result)


def test_should_add_zeros_when_value_is_less_than_number_of_parts() -> None:
    assert 0 in split_integer(2, 4)


def test_uneven_parts_differ_by_at_most_one() -> None:
    parts = split_integer(18, 4)
    assert max(parts) - min(parts) <= 1


def test_uneven_split_has_expected_parts() -> None:
    assert split_integer(18, 4) == [4, 4, 5, 5]


def test_result_has_requested_number_of_parts() -> None:
    assert len(split_integer(18, 4)) == 4


def test_all_parts_are_integers() -> None:
    assert all(
        isinstance(part, int)
        for part in split_integer(18, 4)
    )
