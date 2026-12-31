s = 'madam'

def pal(s):
    if len(s) <= 1:
        return True

    if s[-1:] != s[:1]:
        return False

    else:
        return pal(s[1:-1])

    
print(pal(s))
