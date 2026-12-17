item1 = int(input())
item2 = [0, 1]
while len(item2) <= item1:
    item2.append(item2[-1] + item2[-2])
print(item2[item1])
