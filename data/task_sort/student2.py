def quick(xs):
    if len(xs) <= 1:
        return xs
    pivot, rest = xs[0], xs[1:]
    low = [x for x in rest if x < pivot]
    high = [x for x in rest if x >= pivot]
    return quick(low) + [pivot] + quick(high)

print(quick([int(v) for v in input().split()]))
