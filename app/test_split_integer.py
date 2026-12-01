import app.split_integer as si


def test_sum_of_the_parts_should_be_equal_to_value() -> None:
    assert sum(si.split_integer(17, 4)) == 17
    assert sum(si.split_integer(32, 6)) == 32
    assert sum(si.split_integer(3, 5)) == 3
    assert sum(si.split_integer(100, 7)) == 100
    assert sum(si.split_integer(6, 2)) == 6


def test_should_split_into_equal_parts_when_value_divisible_by_parts() -> None:
    assert si.split_integer(6, 2) == [3, 3]
    assert si.split_integer(10, 5) == [2, 2, 2, 2, 2]
    assert si.split_integer(8, 4) == [2, 2, 2, 2]


def test_should_return_part_equals_to_value_when_split_into_one_part() -> None:
    assert si.split_integer(8, 1) == [8]
    assert si.split_integer(1, 1) == [1]


def test_parts_should_be_sorted_when_they_are_not_equal() -> None:
    assert si.split_integer(17, 4) == [4, 4, 4, 5]
    assert si.split_integer(32, 6) == [5, 5, 5, 5, 6, 6]
    assert si.split_integer(100, 7) == [14, 14, 14, 14, 14, 15, 15]


def test_should_add_zeros_when_value_is_less_than_number_of_parts() -> None:
    assert si.split_integer(3, 5) == [0, 0, 1, 1, 1]
    assert si.split_integer(1, 3) == [0, 0, 1]
    assert si.split_integer(0, 3) == [0, 0, 0]


def split_integer(value: int, number_of_parts: int) -> list[int]:
    base = value // number_of_parts
    remainder = value % number_of_parts

    result = [base] * number_of_parts
    for i in range(remainder):
        result[-1 - i] += 1

    return result
