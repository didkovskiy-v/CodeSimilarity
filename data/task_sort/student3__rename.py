item1 = [int(item5) for item5 in input().split()]
for item2 in range(len(item1)):
    item3 = item2
    for item4 in range(item2 + 1, len(item1)):
        if item1[item4] < item1[item3]:
            item3 = item4
    item1[item2], item1[item3] = (item1[item3], item1[item2])
print(*item1)
