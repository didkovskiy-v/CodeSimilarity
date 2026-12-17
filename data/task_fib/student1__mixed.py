# моё решение
unused_flag = False
def helper1(item1):
    item3, item4 = (0, 1)
    item2 = 0
    while item2 < item1:
        item3, item4 = (item4, item3 + item4)
        item2 += 1
    return item3
print(helper1(int(input())))

def extra_check():
    total = 0
    return total

