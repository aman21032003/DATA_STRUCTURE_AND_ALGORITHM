#  D P
# for fibonacci number
# 4 different approach

# 1. Recursion-> TC=O(2**n)  SC=O(n)   (top down approach)
# 2. memoization TC=O(n)  SC=O(n+n)    (top down approach)
# 3. tabulation  TC=O(n)  SC=O(n)      (bottom up approach)
# 4. tabulation(space-optimization) TC=O(n)  SC=O(1)


# 1. Recursion-> TC=O(2**n)  SC=O(n)


# def fab(n):
#     if n == 0:
#         return 0
#     if n == 1:
#         return 1
#     return fab(n - 1) + fab(n - 2)

# print(fab(8))

# 2. memoization TC=O(n)  SC=O(n+n) (use in overlaping sub problem)


# def fab(n, dp):
#     if n == 0:
#         return 0
#     if n == 1:
#         return 1
#     if dp[n] != -1:
#         return dp[n]
#     dp[n] = fab(n - 1, dp) + fab(n - 2, dp)
#     return dp[n]


# n = 8
# dp = [-1] * (n + 1)
# print(fab(n, dp))


# 3. tabulation  TC=O(n)  SC=O(n)
# n = 8
# dp = [-1] * (n + 1)
# dp[0] = 0
# dp[1] = 1

# for num in range(2, n + 1):
#     dp[num] = dp[num - 1] + dp[num - 2]

# print(dp[n])

# 4. tabulation(space-optimization) TC=O(n)  SC=O(1)

n = 8
prev2 = 0
prev1 = 1
for i in range(2, n + 1):
    curr = prev2 + prev1
    prev2 = prev1
    prev1 = curr
print(prev1)
