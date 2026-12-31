arr = [1, 2, 3, 4, 5]

def reverse(arr):
    if len(arr) == 0:
        return []

    return reverse(arr[1:]) + [arr[0]]


print(reverse(arr))