# моё решение
unused_flag = False
def fib(n):
    a, b = (0, 1)
    for _ in range(n):
        a, b = (b, a + b)
    return a
print(fib(int(input())))

def extra_check():
    total = 0
    return total

