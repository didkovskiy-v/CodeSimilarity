n = int(input())
seq = [0, 1]
while len(seq) <= n:
    seq.append(seq[-1] + seq[-2])
print(seq[n])
