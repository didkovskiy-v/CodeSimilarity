# моё решение
unused_flag = False
item1 = input().lower().replace(' ', '')
item2 = True
item3 = 0
while item3 < len(item1) // 2:
    if item1[item3] != item1[-1 - item3]:
        item2 = False
        break
    item3 += 1
print('yes' if item2 else 'no')

def extra_check():
    total = 0
    return total

