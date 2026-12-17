item1 = input().lower().replace(' ', '')
item2 = True
for item3 in range(len(item1) // 2):
    if item1[item3] != item1[-1 - item3]:
        item2 = False
        break
print('yes' if item2 else 'no')
