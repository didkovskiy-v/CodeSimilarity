# моё решение
unused_flag = False
item1 = [int(item5) for item5 in input().split()]
item2 = 0
while item2 < len(item1):
    item3 = item2
    item4 = item2 + 1
    while item4 < len(item1):
        if item1[item4] < item1[item3]:
            item3 = item4
        item4 += 1
    item1[item2], item1[item3] = (item1[item3], item1[item2])
    item2 += 1
print(*item1)

def extra_check():
    total = 0
    return total

