def helper1(item1):
    item3, item4 = (0, 1)
    for item2 in range(item1):
        item3, item4 = (item4, item3 + item4)
    return item3
print(helper1(int(input())))
