from tasks.sorts.quick_sort.solution import quick_sort


def test_solution_is_callable():
    assert callable(quick_sort)


def test_empty_array():
    assert quick_sort([]) == []


def test_single_element():
    assert quick_sort([42]) == [42]


def test_already_sorted():
    arr = [1, 2, 3, 4, 5]
    assert quick_sort(arr) == [1, 2, 3, 4, 5]


def test_reverse_order():
    arr = [5, 4, 3, 2, 1]
    assert quick_sort(arr) == [1, 2, 3, 4, 5]


def test_with_duplicates():
    arr = [2, -1, 2, -1, 0]
    assert quick_sort(arr) == [-1, -1, 0, 2, 2]


def test_negative_values():
    arr = [7, -2, -1]
    assert quick_sort(arr) == [-2, -1, 7]


def test_large_array():
    arr = list(range(1000, 0, -1))  # 1000..1
    sorted_arr = list(range(1, 1001))
    assert quick_sort(arr) == sorted_arr


def test_partial_sort_subarray():
    arr = [10, 9, 8, 1, 2, 3, 7, 6, 5, 4]
    sorted_arr = quick_sort(arr)
    assert sorted_arr == sorted(arr)
