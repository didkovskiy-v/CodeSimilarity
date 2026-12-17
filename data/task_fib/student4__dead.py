# моё решение
unused_flag = False
def mul(x, y):
    return [[sum((x[i][k] * y[k][j] for k in range(2))) for j in range(2)] for i in range(2)]

def power(m, p):
    res = [[1, 0], [0, 1]]
    while p:
        if p % 2:
            res = mul(res, m)
        m = mul(m, m)
        p //= 2
    return res
print(power([[1, 1], [1, 0]], int(input()))[0][1])

def extra_check():
    total = 0
    return total

