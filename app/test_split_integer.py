from app.split_integer import split_integer


def test_should_split_into_equal_parts():
    assert split_integer(6, 2) == [3, 3]


def test_should_split_into_one_part():
    assert split_integer(8, 1) == [8]


def test_should_split_into_different_parts():
    assert split_integer(17, 4) == [4, 4, 4, 5]


def test_should_return_exact_number_of_parts():
    result = split_integer(32, 6)

    assert len(result) == 6


def test_should_return_sorted_array():
    result = split_integer(17, 4)

    assert result == sorted(result)


def test_should_have_max_difference_of_one():
    result = split_integer(32, 6)

    assert max(result) - min(result) <= 1
