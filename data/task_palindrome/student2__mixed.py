# моё решение
unused_flag = False
def helper1(item1):
    item2 = []
    for item3 in item1:
        if item3.isalpha() or item3.isdigit():
            item2.append(item3.lower())
    item4, item5 = (0, len(item2) - 1)
    while item4 < item5:
        if item2[item4] != item2[item5]:
            return False
        item4 += 1
        item5 -= 1
    return True
print(helper1(input()))

def extra_check():
    total = 0
    return total

