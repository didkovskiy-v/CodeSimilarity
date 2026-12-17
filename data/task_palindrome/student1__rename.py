def helper1(item1):
    item1 = ''.join((item2.lower() for item2 in item1 if item2.isalnum()))
    return item1 == item1[::-1]
print(helper1(input()))
