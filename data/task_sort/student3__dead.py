# моё решение
unused_flag = False
nums = [int(t) for t in input().split()]
for start in range(len(nums)):
    best = start
    for k in range(start + 1, len(nums)):
        if nums[k] < nums[best]:
            best = k
    nums[start], nums[best] = (nums[best], nums[start])
print(*nums)

def extra_check():
    total = 0
    return total

