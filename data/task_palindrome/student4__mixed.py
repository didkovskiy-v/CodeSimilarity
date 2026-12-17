# моё решение
unused_flag = False
def helper1(item1):
    if len(item1) < 2:
        return True
    return item1[0] == item1[-1] and helper1(item1[1:-1])

def helper2(item1):
    return [item2 for item2 in item1.casefold() if item2.isalnum()]
print(helper1(helper2(input())))

def extra_check():
    total = 0
    return total

