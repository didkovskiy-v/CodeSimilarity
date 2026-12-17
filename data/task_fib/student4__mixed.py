# моё решение
unused_flag = False
def helper1(item1, item2):
    return [[sum((item1[item6][item8] * item2[item8][item7] for item8 in range(2))) for item7 in range(2)] for item6 in range(2)]

def helper2(item3, item4):
    item5 = [[1, 0], [0, 1]]
    while item4:
        if item4 % 2:
            item5 = helper1(item5, item3)
        item3 = helper1(item3, item3)
        item4 //= 2
    return item5
print(helper2([[1, 1], [1, 0]], int(input()))[0][1])

def extra_check():
    total = 0
    return total

