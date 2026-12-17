def fib(n):
    a, b = (0, 1)
    _ = 0
    while _ < n:
        a, b = (b, a + b)
        _ += 1
    return a
print(fib(int(input())))
