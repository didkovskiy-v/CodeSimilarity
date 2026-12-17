# моё решение
unused_flag = False
def helper1(item1):
    if len(item1) <= 1:
        return item1
    item4, item5 = (item1[0], item1[1:])
    item2 = [item6 for item6 in item5 if item6 < item4]
    item3 = [item6 for item6 in item5 if item6 >= item4]
    return helper1(item2) + [item4] + helper1(item3)
print(helper1([int(item7) for item7 in input().split()]))

def extra_check():
    total = 0
    return total

