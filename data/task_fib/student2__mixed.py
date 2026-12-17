# моё решение
unused_flag = False
from functools import lru_cache

@lru_cache(maxsize=None)
def helper1(item1):
    return item1 if item1 < 2 else helper1(item1 - 1) + helper1(item1 - 2)
print(helper1(int(input())))

def extra_check():
    total = 0
    return total

