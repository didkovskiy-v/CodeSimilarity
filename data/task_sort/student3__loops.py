nums = [int(t) for t in input().split()]
start = 0
while start < len(nums):
    best = start
    k = start + 1
    while k < len(nums):
        if nums[k] < nums[best]:
            best = k
        k += 1
    nums[start], nums[best] = (nums[best], nums[start])
    start += 1
print(*nums)
