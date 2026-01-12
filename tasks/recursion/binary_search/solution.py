def binary_search(array: list[int], goal: int) -> int:
    left = 0
    right = len(array) - 1

    while left <= right:
        mid = (left + right) // 2

        if array[mid] == goal:
            return mid
        elif array[mid] < goal:
            left = mid + 1
        else:
            right = mid - 1

    return -1