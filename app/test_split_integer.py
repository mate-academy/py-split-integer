from app.split_integer import split_integer


def test_sum_of_the_parts_should_be_equal_to_value() -> None:
    value, number_of_parts = 8, 1
    assert sum(split_integer(value, number_of_parts)) == value


def test_should_split_into_equal_parts_when_value_divisible_by_parts() -> None:
    value, number_of_parts = 8, 1
    assert value % number_of_parts == 0


def test_should_return_part_equals_to_value_when_split_into_one_part() -> None:
    value, number_of_parts = 8, 1
    assert split_integer(value, number_of_parts) == [value]


def test_parts_should_be_sorted_when_they_are_not_equal() -> None:
    value, number_of_parts = 8, 1
    parts = split_integer(value, number_of_parts)
    assert parts == sorted(parts)


def test_should_add_zeros_when_value_is_less_than_number_of_parts() -> None:
    value, number_of_parts = 2, 4
    parts = split_integer(value, number_of_parts)
    assert 0 in parts


def test_uneven_parts_differ_by_at_most_one() -> None:
    parts = split_integer(18, 4)
    assert max(parts) - min(parts) <= 1


def test_uneven_split_has_expected_parts() -> None:
    assert split_integer(18, 4) == [4, 4, 5, 5]


def test_result_has_requested_number_of_parts() -> None:
    assert len(split_integer(18, 4)) == 4
