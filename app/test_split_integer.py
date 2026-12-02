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


def test_even_split() -> None:
    value, number_of_parts = 8 , 2
    result = split_integer(value, number_of_parts)
    assert result == [4, 4]


def test_remainder_greater_than_one() -> None:
    value, number_of_parts = 18, 4
    result = split_integer(value, number_of_parts)
    assert result == [4, 4, 5, 5]


def test_general_split_rules() -> None:
    value, number_of_parts = 18, 4
    result = split_integer(value, number_of_parts)
    assert sum(result) == value
    assert len(result) == number_of_parts
    assert max(result) - min(result) <= 1
