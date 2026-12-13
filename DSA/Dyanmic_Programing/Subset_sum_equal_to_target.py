# a nums list is given
# return true if any subet whichs sum equal to target


# # 1. Recursion-> TC=O(2**n)  SC=O(n)   (top down approach)
# # 2. memoization TC=O(n)  SC=O(n+n)    (top down approach)
# # 3. tabulation  TC=O(n)  SC=O(n)      (bottom up approach)
# # 4. tabulation(space-optimization) TC=O(n)  SC=O(1)


# # 1. Recursion-> TC=O(2**n)  SC=O(n)   (top down approach)
nums = [5, 4, 9, 1, 3, 7, 2]
n = len(nums)
target = 6


def func(index, total):
    if total == 0:
        return True
    if index == 0:
        if nums[0] == total:
            return True
    if index < 0:
        return False
    if nums[index] > total:
        pick = False

    else:
        pick = func(index - 1, total - nums[index])

    not_pick = func(index - 1, total)
    return pick or not_pick


print(func(n - 1, target))


# # 2. memoization TC=O(n*target)  SC=O(n+n*target)    (top down approach)

nums = [5, 4, 9, 1, 3, 7, 2]
n = len(nums)
target = 6


def func(index, total, dp):
    if total == 0:
        return True
    if index == 0:
        if nums[0] == total:
            return True
    if index < 0:
        return False
    if dp[index][total] != -1:
        return dp[index][total]
    if nums[index] > total:
        pick = False

    else:
        pick = func(index - 1, total - nums[index], dp)

    not_pick = func(index - 1, total, dp)
    dp[index][total] = pick or not_pick
    return dp[index][total]


dp = [[-1 for i in range(target + 1)] for i in range(n)]

print(func(n - 1, target, dp))


# # 3. tabulation  TC=O(n*target+n)  SC=O(n*target)      (bottom up approach)

nums = [5, 4, 9, 1, 3, 7, 2]
n = len(nums)
target = 6

dp = [[False for i in range(target + 1)] for i in range(n)]

for index in range(n):
    dp[index][0] = True
if nums[0] <= target:
    dp[0][nums[0]] = True

for index in range(1, n):
    for total in range(target + 1):
        if nums[index] > total:
            pick = False
        else:
            pick = dp[index - 1][total - nums[index]]
        not_pick = dp[index - 1][total]
        dp[index][total] = pick or not_pick

print(dp[n - 1][target])


# # 4. tabulation(space-optimization) TC=O(n*target)  SC=O(2*target)  # not imp

nums = [5, 4, 9, 1, 3, 7, 2]
n = len(nums)
target = 6
prev = [False for i in range(target + 1)]

prev[0] = True
if nums[0] <= target:
    prev[nums[0]] = True

for index in range(1, n):
    curr = [False for i in range(target + 1)]
    for total in range(target + 1):
        if nums[index] > total:
            pick = False
        else:
            pick = prev[total - nums[index]]
        not_pick = prev[total]
        curr[total] = pick or not_pick
    prev = curr
print(prev[target])
