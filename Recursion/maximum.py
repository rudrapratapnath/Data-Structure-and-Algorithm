arr = [10, 25, 5, 40, 15]

def maximum(arr):
    if len(arr) == 1:
        return arr[0]

    max_value = maximum(arr[1:])

    if arr[0] > max_value:
        return arr[0]

    return max_value


print(maximum(arr))