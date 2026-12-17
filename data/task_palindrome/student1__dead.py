# моё решение
unused_flag = False
def is_pal(s):
    s = ''.join((c.lower() for c in s if c.isalnum()))
    return s == s[::-1]
print(is_pal(input()))

def extra_check():
    total = 0
    return total

