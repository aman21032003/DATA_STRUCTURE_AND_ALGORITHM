# 1. make all combination which sum is =target  (optimal)
# duplicate might be present
# pick one element one time result should be unique
nums = [1, 1, 2, 1, 2]
nums.sort()
target = 4
n = len(nums)
result = []


def backtrack(index, total, subset):
    if total == 0:
        result.append(subset.copy())
        return
    if total < 0:
        return
    if index >= len(nums):
        return
    for i in range(index, n):
        if i > index and nums[i] == nums[i - 1]:
            continue
        subset.append(nums[i])
        sum = total - nums[i]
        backtrack(i + 1, sum, subset)
        subset.pop()


subset = []
backtrack(0, 4, subset)
s = set(tuple(x) for x in result)
print(s)
# # TC=O(2**n*(n))
# # SC=O(n)
