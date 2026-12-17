# моё решение
unused_flag = False
def helper1(item1):
    item2 = 0
    while item2 < len(item1):
        item3 = 0
        while item3 < len(item1) - item2 - 1:
            if item1[item3] > item1[item3 + 1]:
                item1[item3], item1[item3 + 1] = (item1[item3 + 1], item1[item3])
            item3 += 1
        item2 += 1
    return item1
print(helper1(list(map(int, input().split()))))

def extra_check():
    total = 0
    return total

