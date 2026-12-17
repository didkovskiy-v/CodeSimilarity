# моё решение
unused_flag = False
def pal(s):
    if len(s) < 2:
        return True
    return s[0] == s[-1] and pal(s[1:-1])

def clean(s):
    return [c for c in s.casefold() if c.isalnum()]
print(pal(clean(input())))

def extra_check():
    total = 0
    return total

