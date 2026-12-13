# # give minimum path sum for start to end of matrix every element have  a cost
# # only u move diagonal right down or  only down or diagonal left down
# # logic-> go left up and up  and right up from end

# # 1. Recursion-> TC=O(2**n)  SC=O(n)   (top down approach)
# # 2. memoization TC=O(n)  SC=O(n+n)    (top down approach)
# # 3. tabulation  TC=O(n)  SC=O(n)      (bottom up approach)
# # 4. tabulation(space-optimization) TC=O(n)  SC=O(1)


# # 1. Recursion-> TC=O(3**(n*m))  SC=O(n)   (top down approach)

nums = [[2, 1, 3, 9], [6, 5, 4, 14], [7, 8, 9, 19], [1, 14, 20, 24]]
r = len(nums)
c = len(nums[0])


def func(i, j, nums):
    if j < 0 or j >= c:
        return float("inf")
    if i == 0:
        return nums[0][j]
    up = nums[i][j] + func(i - 1, j, nums)
    left = nums[i][j] + func(i - 1, j - 1, nums)
    right = nums[i][j] + func(i - 1, j + 1, nums)
    return min(up, left, right)


def minsum():
    mini = float("inf")
    for j in range(c):
        mini = min(mini, func(r - 1, j, nums))
    return mini


print(minsum())

# # 2. memoization TC=O(n*m)  SC=O(n+n*m)    (top down approach)

nums = [[2, 1, 3, 9], [6, 5, 4, 14], [7, 8, 9, 19], [1, 14, 20, 24]]
r = len(nums)
c = len(nums[0])

dp = [[None for i in range(r)] for j in range(c)]


def func(i, j, nums, dp):
    if j < 0 or j >= c:
        return float("inf")
    if i == 0:
        return nums[0][j]
    if dp[i][j] != None:
        return dp[i][j]
    up = nums[i][j] + func(i - 1, j, nums, dp)
    left = nums[i][j] + func(i - 1, j - 1, nums, dp)
    right = nums[i][j] + func(i - 1, j + 1, nums, dp)
    dp[i][j] = min(up, left, right)
    return dp[i][j]


def minsum():
    mini = float("inf")
    for j in range(c):
        mini = min(mini, func(r - 1, j, nums, dp))
    return mini


print(minsum())


# # 3. tabulation  TC=O(n*m)  SC=O(n*m)      (bottom up approach)

nums = [[2, 1, 3, 9], [6, 5, 4, 14], [7, 8, 9, 19], [1, 14, 20, 24]]
r = len(nums)
c = len(nums[0])


def minsum(nums, dp):
    dp = [[None for i in range(r)] for j in range(c)]
    for j in range(c):
        dp[0][j] = nums[0][j]
    for i in range(1, r):
        for j in range(c):

            if j == 0:
                left = float("inf")
            else:
                left = nums[i][j] + dp[i - 1][j - 1]
            up = nums[i][j] + dp[i - 1][j]

            if j == c - 1:
                right = float("inf")
            else:
                right = nums[i][j] + dp[i - 1][j + 1]

            dp[i][j] = min(up, left, right)
    mini = float("inf")
    for j in range(c):
        mini = min(mini, dp[r - 1][j])

    return mini


dp = [[None for i in range(r)] for j in range(c)]
print(minsum(nums, dp))


# # 4. tabulation(space-optimization) TC=O(n*m)  SC=O(1)

nums = [[2, 1, 3, 9], [6, 5, 4, 14], [7, 8, 9, 19], [1, 14, 20, 24]]
r = len(nums)
c = len(nums[0])


def minsum(nums):
    prev = [None for j in range(c)]
    for j in range(c):
        prev[j] = nums[0][j]
    for i in range(1, r):
        curr = [None for j in range(c)]
        for j in range(c):
            if j == 0:
                left = float("inf")
            else:
                left = nums[i][j] + prev[j - 1]
            up = nums[i][j] + prev[j]

            if j == c - 1:
                right = float("inf")
            else:
                right = nums[i][j] + prev[j + 1]

            curr[j] = min(up, left, right)
        prev = curr

    return min(prev)


print(minsum(nums))
