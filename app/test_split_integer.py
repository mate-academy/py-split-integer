import app.split_integer as si


def test_examples_from_task_description() -> None:
    assert si.split_integer(8, 1) == [8]
    assert si.split_integer(6, 2) == [3, 3]
    assert si.split_integer(17, 4) == [4, 4, 4, 5]
    assert si.split_integer(32, 6) == [5, 5, 5, 5, 6, 6]


def test_sum_of_the_parts_should_be_equal_to_value() -> None:
    for value, parts in [(17, 4), (32, 6), (3, 5), (100, 7), (6, 2)]:
        assert sum(si.split_integer(value, parts)) == value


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

    for value, parts in [(17, 4), (32, 6), (100, 7)]:
        result = si.split_integer(value, parts)
        assert result == sorted(result)


def test_should_add_zeros_when_value_is_less_than_number_of_parts() -> None:
    assert si.split_integer(3, 5) == [0, 0, 1, 1, 1]
    assert si.split_integer(1, 3) == [0, 0, 1]
    assert si.split_integer(0, 3) == [0, 0, 0]


def test_result_should_have_exactly_number_of_parts_elements() -> None:
    for value, parts in [(8, 1), (6, 2), (17, 4), (32, 6), (3, 5), (100, 7)]:
        assert len(si.split_integer(value, parts)) == parts


def test_difference_between_max_and_min_should_be_at_most_one() -> None:
    for value, parts in [(17, 4), (32, 6), (3, 5), (100, 7), (6, 2)]:
        result = si.split_integer(value, parts)
        assert max(result) - min(result) <= 1


def test_every_part_should_be_an_integer() -> None:
    for value, parts in [(8, 1), (6, 2), (17, 4), (32, 6), (3, 5), (100, 7)]:
        result = si.split_integer(value, parts)
        for part in result:
            assert isinstance(part, int), (
                f"Part {part!r} of split_integer({value}, {parts}) "
                f"is not an int"
            )
