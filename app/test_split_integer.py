from app.split_integer import split_integer


def test_sum_of_the_parts_should_be_equal_to_value() -> None:
    value = 12
    result = sum(split_integer(value ,3))
    assert result == value


def test_should_split_into_equal_parts_when_value_divisible_by_parts() -> None:
    result = split_integer(6, 2)
    assert result == [3,3]


def test_should_return_part_equals_to_value_when_split_into_one_part() -> None:
    result = split_integer(8,1)
    assert result == [8]


def test_parts_should_be_sorted_when_they_are_not_equal() -> None:
    result = split_integer(17, 4)
    assert result == sorted(result)


def test_should_add_zeros_when_value_is_less_than_number_of_parts() -> None:
    result = split_integer(2,5)
    assert result == [0,0,0,1,1]


def test_should_return_exactly_number_of_parts_elements() -> None:
    number_of_parts = 4
    result = split_integer(17, number_of_parts)
    assert len(result) == number_of_parts


def test_difference_between_max_and_min_should_not_be_more_than_one() -> None:
    result = split_integer(2,5)
    assert max(result) - min(result) <= 1