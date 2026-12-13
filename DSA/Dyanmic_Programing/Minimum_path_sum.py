# # give minimum path sum for start to end of matrix every element have  a cost
# # only u move right or doen
# # logic-> go left and up from end
# # 1. Recursion-> TC=O(2**n)  SC=O(n)   (top down approach)
# # 2. memoization TC=O(n)  SC=O(n+n)    (top down approach)
# # 3. tabulation  TC=O(n)  SC=O(n)      (bottom up approach)
# # 4. tabulation(space-optimization) TC=O(n)  SC=O(1)


# # 1. Recursion-> TC=O(2**(n*m))  SC=O(n)   (top down approach)
# grid = [[1, 3, 1], [1, 5, 1], [4, 2, 1]]
# m = len(grid)
# n = len(grid[0])


# def func(i, j, grid):
#     if i == 0 and j == 0:
#         return grid[0][0]

#     if i < 0 or j < 0:
#         return float("inf")

#     up = func(i - 1, j, grid)
#     left = func(i, j - 1, grid)
#     return grid[i][j] + min(up, left)


# print(func(m - 1, n - 1, grid))


# # 2. memoization TC=O(m*n)  SC=O(n+n)    (top down approach)

# grid = [[1, 3, 1], [1, 5, 1], [4, 2, 1]]
# m = len(grid)
# n = len(grid[0])


# def func(i, j, grid, dp):
#     if i == 0 and j == 0:
#         return grid[0][0]

#     if i < 0 or j < 0:
#         return float("inf")
#     if dp[i][j] != -1:
#         return dp[i][j]
#     up = func(i - 1, j, grid, dp)
#     left = func(i, j - 1, grid, dp)
#     dp[i][j] = grid[i][j] + min(up, left)
#     return dp[i][j]


# dp = [[-1 for _ in range(m)] for _ in range(n)]
# print(func(m - 1, n - 1, grid, dp))


# # 3. tabulation  TC=O(n*m)  SC=O(n*m)      (bottom up approach)

grid = [[1, 3, 1], [1, 5, 1], [4, 2, 1]]
m = len(grid)
n = len(grid[0])
dp = [[-1 for _ in range(m)] for _ in range(n)]

dp[0][0] = grid[0][0]
for i in range(m):
    for j in range(n):
        if i == 0 and j == 0:
            continue
        if i == 0:
            up = float("inf")
        else:
            up = dp[i - 1][j]
        if j == 0:
            left = float("inf")
        else:
            left = dp[i][j - 1]
        dp[i][j] = grid[i][j] + min(up, left)

print(dp[n - 1][m - 1])


# # 4. tabulation(space-optimization) TC=O(n*m)  SC=O(1)
grid = [[1, 3, 1], [1, 5, 1], [4, 2, 1]]
m = len(grid)
n = len(grid[0])

prev = [0] * n
for i in range(m):
    curr = [0] * n
    for j in range(n):
        if i == 0 and j == 0:
            curr[0] = grid[0][0]
            continue
        if i > 0:
            up = prev[j]
        else:
            up = float("inf")
        if j > 0:
            left = curr[j - 1]
        else:
            left = float("inf")
        curr[j] = grid[i][j] + min(up, left)
    prev = curr.copy()

print(prev[n - 1])
