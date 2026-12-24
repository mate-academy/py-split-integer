from app import split_integer


def test_should_split_into_equal_parts_when_value_divisible_by_parts() -> None:
    assert split_integer.split_integer(6, 2) == [3, 3]


def test_should_return_part_equals_to_value_when_split_into_one_part() -> None:
    assert split_integer.split_integer(8, 1) == [8]


def test_should_split_with_one_part_incremented() -> None:
    assert split_integer.split_integer(17, 4) == [4, 4, 4, 5]


def test_should_increment_several_last_parts_when_remainder_is_big() -> None:
    assert split_integer.split_integer(32, 6) == [5, 5, 5, 5, 6, 6]


def test_should_return_parts_sorted_ascending() -> None:
    parts = split_integer.split_integer(32, 6)
    assert parts == sorted(parts)


def test_should_return_zeros_when_value_less_than_parts() -> None:
    assert split_integer.split_integer(3, 5) == [0, 0, 1, 1, 1]
