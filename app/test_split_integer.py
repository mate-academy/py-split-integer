import app.split_integer as split_integer_module


def test_sum_of_the_parts_should_be_equal_to_value() -> None:
    assert sum(split_integer_module.split_integer(32, 6)) == 32


def test_should_split_into_equal_parts_when_value_divisible_by_parts() -> None:
    assert split_integer_module.split_integer(6, 2) == [3, 3]


def test_should_return_part_equals_to_value_when_split_into_one_part() -> None:
    assert split_integer_module.split_integer(8, 1) == [8]


def test_parts_should_be_sorted_when_they_are_not_equal() -> None:
    result = split_integer_module.split_integer(17, 4)
    assert result == sorted(result)


def test_should_add_zeros_when_value_is_less_than_number_of_parts() -> None:
    assert split_integer_module.split_integer(3, 5) == [0, 0, 1, 1, 1]


def test_difference_between_numbers_should_be_less_or_equal_one() -> None:
    result = split_integer_module.split_integer(17, 4)
    assert max(result) - min(result) <= 1
