# моё решение
unused_flag = False
n = int(input())
seq = [0, 1]
while len(seq) <= n:
    seq.append(seq[-1] + seq[-2])
print(seq[n])

def extra_check():
    total = 0
    return total

