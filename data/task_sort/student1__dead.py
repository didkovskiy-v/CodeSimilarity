# моё решение
unused_flag = False
def bubble(a):
    for i in range(len(a)):
        for j in range(len(a) - i - 1):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = (a[j + 1], a[j])
    return a
print(bubble(list(map(int, input().split()))))

def extra_check():
    total = 0
    return total

