def helper1(item1):
    for item2 in range(len(item1)):
        for item3 in range(len(item1) - item2 - 1):
            if item1[item3] > item1[item3 + 1]:
                item1[item3], item1[item3 + 1] = (item1[item3 + 1], item1[item3])
    return item1
print(helper1(list(map(int, input().split()))))
