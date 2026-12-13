# in a triangle shape array  go from start level to end level
# select any path give minimum path sum to reach last level
# u can only go down and diagnoly down right | \


# 1. Recursion-> TC=O(2**n)  SC=O(n)   (top down approach)
# 2. memoization TC=O(n)  SC=O(n+n)    (top down approach)
# 3. tabulation  TC=O(n)  SC=O(n)      (bottom up approach)
# 4. tabulation(space-optimization) TC=O(n)  SC=O(1)

# 1. Recursion-> TC=O(2**(all element))  SC=O(r)   (top down approach)

nums = [
    [2],
    [3, 4],
    [
        6,
        5,
        7,
    ],
    [4, 1, 8, 3],
]  # forms a triangle
r = len(nums)
c = len(nums[r - 1])


def func(i, j, nums):
    if i == r - 1:
        return nums[i][j]

    down = nums[i][j] + func(i + 1, j, nums)
    dia = nums[i][j] + func(i + 1, j + 1, nums)
    return min(down, dia)


print(func(0, 0, nums))


# 2. memoization TC=O(2**(r))  SC=O(r)    (top down approach)

nums = [
    [2],
    [3, 4],
    [
        6,
        5,
        7,
    ],
    [4, 1, 8, 3],
]  # forms a triangle
r = len(nums)
c = len(nums[r - 1])


def func(i, j, nums, dp):
    if i == r - 1:
        return nums[i][j]
    if dp[i][j] != -1:
        return dp[i][j]
    down = nums[i][j] + func(i + 1, j, nums, dp)
    dia = nums[i][j] + func(i + 1, j + 1, nums, dp)
    dp[i][j] = min(down, dia)
    return dp[i][j]


dp = [[-1 for _ in range(c)] for _ in range(r)]

print(func(0, 0, nums, dp))


# 3. tabulation  TC=O(n*m)  SC=O(n*m)      (bottom up approach)

nums = [
    [2],
    [3, 4],
    [
        6,
        5,
        7,
    ],
    [4, 1, 8, 3],
]
# forms a triangle
r = len(nums)
c = len(nums[r - 1])
dp = [[-1 for _ in range(c)] for _ in range(r)]

for j in range(r):
    dp[r - 1][j] = nums[r - 1][j]

for i in range(r - 2, -1, -1):
    for j in range(i + 1):
        down = nums[i][j] + func(i + 1, j, nums, dp)
        dia = nums[i][j] + func(i + 1, j + 1, nums, dp)
        dp[i][j] = min(down, dia)

print(dp[0][0])


# 4. tabulation(space-optimization) TC=O(n*m)  SC=O(1)


nums = [
    [2],
    [3, 4],
    [
        6,
        5,
        7,
    ],
    [4, 1, 8, 3],
]
# forms a triangle
r = len(nums)
c = len(nums[r - 1])
prev = [-1] * r

for j in range(r):
    prev[j] = nums[r - 1][j]

for i in range(r - 2, -1, -1):
    curr = [-1] * (i + 1)
    for j in range(i + 1):
        down = nums[i][j] + prev[j]
        dia = nums[i][j] + prev[j + 1]
        curr[j] = min(down, dia)
    prev = curr.copy()
print(prev[0])
