def helper1(item1):
    for item2 in range(1, len(item1)):
        item3 = item1[item2]
        item4 = item2
        while item4 > 0 and item1[item4 - 1] > item3:
            item1[item4] = item1[item4 - 1]
            item4 -= 1
        item1[item4] = item3
    return item1

def helper2():
    return [float(item5) for item5 in input().split(',')]
print(helper1(helper2()))
