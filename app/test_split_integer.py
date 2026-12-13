from app.split_integer import split_integer

def test_sum_of_the_parts_should_be_equal_to_value() -> None:
    value = 8
    number_of_parts = 3
    result = sum(split_integer(value, number_of_parts))
    assert result == value


def test_should_split_into_equal_parts_when_value_divisible_by_parts() -> None:
    value = 12
    number_of_parts = 3
    arr = split_integer(value, number_of_parts)
    result = [4, 4, 4]
    assert result == arr



def test_should_return_part_equals_to_value_when_split_into_one_part() -> None:
    value = 10
    number_of_parts = 1
    result = split_integer(value, number_of_parts)
    assert result[0] == value


def test_parts_should_be_sorted_when_they_are_not_equal() -> None:
    value = 13
    number_of_parts = 3
    arr = split_integer(value, number_of_parts)
    result = [4, 4, 5]
    assert result == arr


def test_should_add_zeros_when_value_is_less_than_number_of_parts() -> None:
    value = 1
    number_of_parts = 3
    arr = split_integer(value, number_of_parts)
    result = [0, 0, value]
    assert arr == result
