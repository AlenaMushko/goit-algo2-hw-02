def find_min_max(arr: list[int]) -> tuple[int, int]:
    if not isinstance(arr, list):
        raise TypeError("arr must be a list")

    if not arr:
        raise ValueError("array must be not empty")

    min = arr[0]
    max = arr[0]

    if len(arr) == 1:
        return min, max

    if len(arr) == 2:
        if arr[0] < arr[1]:
            return arr[0], arr[1]
        return arr[1], arr[0]

    mid = len(arr) // 2
    left_min, left_max = find_min_max(arr[:mid])
    right_min, right_max = find_min_max(arr[mid:])

    min = left_min if left_min < right_min else right_min
    max = left_max if left_max > right_max else right_max

    return min, max
