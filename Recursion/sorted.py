a = [1, 2, 3, 4, 5]

def sorts(a):
    if len(a) <= 1:
        return True

    if a[0] > a[1]:
        return False

    return sorts(a[1:])

print(sorts(a))
    