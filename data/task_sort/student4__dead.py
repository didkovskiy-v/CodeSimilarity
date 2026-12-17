# моё решение
unused_flag = False
def insertion(data):
    for i in range(1, len(data)):
        key = data[i]
        pos = i
        while pos > 0 and data[pos - 1] > key:
            data[pos] = data[pos - 1]
            pos -= 1
        data[pos] = key
    return data

def read():
    return [float(x) for x in input().split(',')]
print(insertion(read()))

def extra_check():
    total = 0
    return total

