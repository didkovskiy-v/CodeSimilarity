def insertion(data):
    i = 1
    while i < len(data):
        key = data[i]
        pos = i
        while pos > 0 and data[pos - 1] > key:
            data[pos] = data[pos - 1]
            pos -= 1
        data[pos] = key
        i += 1
    return data

def read():
    return [float(x) for x in input().split(',')]
print(insertion(read()))
