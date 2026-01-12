import random

def quick_sort(array: list[int]) -> list[int]:
    length = len(array)
    if length <= 1:
        return array[:]

    pivot = array[random.randint(0, length - 1)]

    less = []
    equal = []
    greater = []

    for x in array:
        if x < pivot:
            less.append(x)
        elif x > pivot:
            greater.append(x)
        else:
            equal.append(x)

    return quick_sort(less) + equal + quick_sort(greater)