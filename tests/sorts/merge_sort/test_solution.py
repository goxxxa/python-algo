from tasks.sorts.merge_sort.solution import merge_sort


def test_solution_is_callable():
    assert callable(merge_sort)


def test_empty_array():
    assert merge_sort([]) == []


def test_single_element():
    assert merge_sort([42]) == [42]


def test_already_sorted():
    arr = [1, 2, 3, 4, 5]
    assert merge_sort(arr) == [1, 2, 3, 4, 5]


def test_reverse_order():
    arr = [5, 4, 3, 2, 1]
    assert merge_sort(arr) == [1, 2, 3, 4, 5]


def test_with_duplicates():
    arr = [2, -1, 2, -1, 0]
    assert merge_sort(arr) == [-1, -1, 0, 2, 2]


def test_negative_values():
    arr = [7, -2, -1]
    assert merge_sort(arr) == [-2, -1, 7]


def test_large_array():
    arr = list(range(1000, 0, -1))
    sorted_arr = list(range(1, 1001))
    assert merge_sort(arr) == sorted_arr

