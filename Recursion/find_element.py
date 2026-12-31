arr = [10, 20, 30, 40, 50]
target = 30

def find(arr, target):
    if len(arr) == 0:
        return False

    if arr[0] == target:
        return True

    return find(arr[1:], target)


print(find(arr, target))