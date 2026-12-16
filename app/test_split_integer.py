from app.split_integer import split_integer


def test_sum_of_the_parts_should_be_equal_to_value() -> None:
    value = 17
    number_of_parts = 4
    result = split_integer(value, number_of_parts)
    assert sum(result) == value


def test_should_split_into_equal_parts_when_value_divisible_by_parts() -> None:
    value = 18
    number_of_parts = 6
    result = split_integer(value, number_of_parts)
    assert result == [3, 3, 3, 3, 3, 3]


def test_should_return_part_equals_to_value_when_split_into_one_part() -> None:
    value = 10
    number_of_parts = 1
    result = split_integer(value, number_of_parts)
    assert result == [value]


def test_parts_should_be_sorted_when_they_are_not_equal() -> None:
    value = 13
    number_of_parts = 2
    result = split_integer(value, number_of_parts)
    assert sorted(result) == result
    assert max(result) - min(result) <= 1 and sum(result) == value


def test_should_add_zeros_when_value_is_less_than_number_of_parts() -> None:
    value = 3
    number_of_parts = 7
    result = split_integer(value, number_of_parts)
    assert len(result) == number_of_parts
    assert 0 in result and max(result) - min(result) <= 1


def test_only_last_number_is_incremented() -> None:
    value = 32
    number_of_parts = 6
    result = split_integer(value, number_of_parts)
    assert result == [5, 5, 5, 5, 6, 6]
