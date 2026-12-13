# in a list coins are given contain by house now house in circulur manner
# a robberer gone rob this cins but he cant rob to connrctrd house
# find max coin can get robed


# 1. Recursion-> TC=O(2**n)  SC=O(n)
nums = [2, 7, 9, 3, 1]
n = len(nums)


def func(index, nums):
    if n == 1:
        return nums[0]
    if index == 0:
        return nums[0]
    if index < 0:
        return 0
    pick = nums[index] + func(index - 2, nums)
    not_pick = func(index - 1, nums)
    return max(pick, not_pick)


x = func(n - 2, nums[0 : n - 1])
y = func(n - 2, nums[1:n])
print(max(x, y))
