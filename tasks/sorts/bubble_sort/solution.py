def bubble_sort(array: list[int]) -> list[list[int]]:

    length = len(array)
    result = []
    temp = array[:]

    for i in range(length - 1):
        swapped = False

        for j in range(0, length - 1 - i):
            if temp[j] > temp[j + 1]:
                temp[j], temp[j + 1] = temp[j + 1], temp[j]
                swapped = True

        if swapped:
            result.append(temp[:])
        else:
            break

    if not result:
        result.append(temp[:])

    return result