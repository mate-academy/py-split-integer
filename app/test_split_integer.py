from app.split_integer import split_integer


def test_sum_of_the_parts_should_be_equal_to_value() -> None:
    assert sum(split_integer(value=8, number_of_parts=1)) == 8
    assert sum(split_integer(value=6, number_of_parts=2)) == 6
    assert sum(split_integer(value=17, number_of_parts=4)) == 17
    assert sum(split_integer(value=32, number_of_parts=6)) == 32


def test_should_split_into_equal_parts_when_value_divisible_by_parts() -> None:
    equal_parts_one = split_integer(value=8, number_of_parts=1)
    assert equal_parts_one == [8]
    assert len(equal_parts_one) == 1

    equal_parts_two = split_integer(value=6, number_of_parts=2)
    assert equal_parts_two == [3, 3]
    assert len(equal_parts_two) == 2


def test_should_return_part_equals_to_value_when_split_into_one_part() -> None:
    single_part = split_integer(value=8, number_of_parts=1)
    assert single_part == [8]
    assert len(single_part) == 1


def test_parts_should_be_sorted_when_they_are_not_equal() -> None:
    parts_from_17 = split_integer(value=17, number_of_parts=4)
    assert parts_from_17 == [4, 4, 4, 5]
    assert parts_from_17 == sorted(parts_from_17)
    assert len(parts_from_17) == 4
    assert max(parts_from_17) - min(parts_from_17) <= 1

    parts_from_32 = split_integer(value=32, number_of_parts=6)
    assert parts_from_32 == [5, 5, 5, 5, 6, 6]
    assert parts_from_32 == sorted(parts_from_32)
    assert len(parts_from_32) == 6
    assert max(parts_from_32) - min(parts_from_32) <= 1


def test_should_add_zeros_when_value_is_less_than_number_of_parts() -> None:
    parts_with_zero = split_integer(value=3, number_of_parts=5)
    assert parts_with_zero == [0, 0, 1, 1, 1]
    assert len(parts_with_zero) == 5
    assert max(parts_with_zero) - min(parts_with_zero) <= 1
