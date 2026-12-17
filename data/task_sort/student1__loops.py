def bubble(a):
    i = 0
    while i < len(a):
        j = 0
        while j < len(a) - i - 1:
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = (a[j + 1], a[j])
            j += 1
        i += 1
    return a
print(bubble(list(map(int, input().split()))))
