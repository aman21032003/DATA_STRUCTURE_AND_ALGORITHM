# there is stair with there markrd value(height)
# u have to cross the stairs with using difference of values of stairs
# u can jump 1 or 2 ata time u are at first stair


# 1. Recursion-> TC=O(2**n)  SC=O(n)   (top down approach)
# 2. memoization TC=O(n)  SC=O(n+n)    (top down approach)
# 3. tabulation  TC=O(n)  SC=O(n)      (bottom up approach)
# 4. tabulation(space-optimization) TC=O(n)  SC=O(1)


# 1. Recursion-> TC=O(2**n)  SC=O(n)   (top down approach)

# height = [20, 30, 40, 20]


# def func(index):
#     if index == 0:
#         return 0
#     jump1 = func(index - 1) + abs(height[index - 1] - height[index])
#     if index > 1:
#         jump2 = func(index - 2) + abs(height[index - 1] - height[index - 2])
#     else:
#         jump2 = float("inf")

#     return min(jump1, jump2)


# print(func(3))


# 2. memoization TC=O(n)  SC=O(n+n)    (top down approach)

# height = [20, 30, 40, 20]
# def func(index, dp):
#     if index == 0:
#         return 0

#     if dp[index] != -1:
#         return dp[index]
#     jump1 = func(index - 1, dp) + abs(height[index - 1] - height[index])
#     if index > 1:
#         jump2 = func(index - 2, dp) + abs(height[index - 1] - height[index - 2])
#     else:
#         jump2 = float("inf")

#     return min(jump1, jump2)


# n = 3
# dp = [-1] * (n + 1)
# print(func(n, dp))


# 3. tabulation  TC=O(n)  SC=O(n)      (bottom up approach)
# height = [20, 30, 40, 20]
# k = 3
# n = len(height)
# dp = [-1] * (n + 1)
# dp[0] = 0
# for index in range(1, n):
#     jump1 = dp[index - 1] + abs(height[index - 1] - height[index])
#     if index > 1:
#         jump2 = dp[index - 2] + abs(height[index - 1] - height[index - 2])
#     else:
#         jump2 = float("inf")
#     dp[index] = min(jump1, jump2)

# print(dp[k])


# 4. tabulation(space-optimization) TC=O(n)  SC=O(1)

height = [20, 30, 40, 20]
k = 3
n = len(height)
prev1 = 0
prev2 = 0

for index in range(1, k + 1):
    jump1 = prev1 + abs(height[index - 1] - height[index])
    if index > 1:
        jump2 = prev2 + abs(height[index - 1] - height[index - 2])
    else:
        jump2 = float("inf")
    curr = min(jump1, jump2)
    prev2 = prev1
    prev1 = curr

print(prev1)
