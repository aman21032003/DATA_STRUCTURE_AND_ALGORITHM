# in a list coins are given contain by house
# a robberer gone rob this cins but he cant rob to connrctrd house
# find max coin can get robed


# 1. Recursion-> TC=O(2**n)  SC=O(n)   (top down approach)
# 2. memoization TC=O(n)  SC=O(n+n)    (top down approach)
# 3. tabulation  TC=O(n)  SC=O(n)      (bottom up approach)
# 4. tabulation(space-optimization) TC=O(n)  SC=O(1)

# 1. Recursion-> TC=O(2**n)  SC=O(n)
nums = [2, 7, 9, 3, 1]
n = len(nums)

import time

s = time.time()


def func(index):
    if index == 0:
        return nums[0]
    if index < 0:
        return 0
    pick = nums[index] + func(index - 2)
    not_pick = func(index - 1)
    return max(pick, not_pick)


print(func(n - 1))
e = time.time()
print(e - s)


# 2. memoization TC=O(n)  SC=O(n+n)    (top down approach)
import time

s = time.time()
nums = [2, 7, 9, 3, 1]


def func(index, dp):
    if index == 0:
        return nums[0]
    if index < 0:
        return 0
    if dp[index] != -1:
        return dp[index]
    pick = nums[index] + func(index - 2, dp)
    not_pick = func(index - 1, dp)
    dp[index] = max(pick, not_pick)
    return dp[index]


n = len(nums)
dp = [-1] * (n + 1)
print(func(n - 1, dp))
e = time.time()
print(e - s)


# 3. tabulation  TC=O(n)  SC=O(n)      (bottom up approach)

import time

s = time.time()
nums = [2, 7, 9, 3, 1]
n = len(nums)
dp = [-1] * (n)

for index in range(n):
    if index > 1:
        pick = nums[index] + dp[index - 2]
    else:
        pick = nums[index]
    not_pick = dp[index - 1]
    dp[index] = max(pick, not_pick)
print(dp[n - 1])
e = time.time()
print(e - s)

# 4. tabulation(space-optimization) TC=O(n)  SC=O(1)

import time

s = time.time()
nums = [2, 7, 9, 3, 1]
n = len(nums)

prev1 = nums[0]
prev2 = 0

for index in range(1, n):
    if index > 1:
        pick = nums[index] + prev2
    else:
        pick = nums[index]
    not_pick = prev1
    curr = max(pick, not_pick)
    prev2 = prev1
    prev1 = curr


print(prev1)
e = time.time()
print(e - s)
