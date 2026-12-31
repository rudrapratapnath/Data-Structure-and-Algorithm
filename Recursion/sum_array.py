a = [1, 2, 3, 4, 5]

def s(a):
    if len(a) < 1:
        return 0

    return a[0] + s(a[1:])

print(s(a))