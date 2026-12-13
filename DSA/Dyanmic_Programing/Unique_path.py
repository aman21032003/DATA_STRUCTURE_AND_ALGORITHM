# in a matrix of 0 1 find no. of path to reach end only go with 0 can go down and right only from start
# logic-> go left and up from end

# 1. Recursion-> TC=O(2**n)  SC=O(n)   (top down approach)
# 2. memoization TC=O(n)  SC=O(n+n)    (top down approach)
# 3. tabulation  TC=O(n)  SC=O(n)      (bottom up approach)
# 4. tabulation(space-optimization) TC=O(n)  SC=O(1)

# 1. Recursion-> TC=O(2**(n*m))  SC=O(m+n)   (top down approach)


grid = [[0, 0, 0, 0], [0, 1, 0, 0], [0, 1, 1, 0], [0, 1, 0, 0]]


class solution:
    def solve(self, i, j, grid):
        if i == 0 and j == 0:
            if grid[i][j] == 1:
                return 0
            return 1

        if i < 0 or j < 0:
            return 0
        if grid[i][j] == 1:
            return 0
        up = self.solve(i - 1, j, grid)
        left = self.solve(i, j - 1, grid)
        return up + left

    def path(self, grid):
        m = len(grid)
        n = len(grid[0])

        return self.solve(m - 1, n - 1, grid)


obj = solution()
x = obj.path(grid)
print(x)

# TC=O(*mn)  SC=O(m*n)


# 2. memoization TC=O(m*n)  SC=O(n+m)    (top down approach)

grid = [[0, 0, 0, 0], [0, 1, 0, 0], [0, 1, 1, 0], [0, 1, 0, 0]]


class solution:
    def solve(self, i, j, grid, dp):
        if i == 0 and j == 0:
            return 1
        if grid[i][j] == 1:
            return 0
        if dp[i][j] != -1:
            return dp[i][j]
        if i < 0 or j < 0:
            return 0
        if grid[i][j] == 1:
            return 0
        up = self.solve(i - 1, j, grid, dp)
        left = self.solve(i, j - 1, grid, dp)
        dp[i][j] = up + left
        return dp[i][j]

    def path(self, grid, dp):
        m = len(grid)
        n = len(grid[0])

        return self.solve(m - 1, n - 1, grid, dp)


n = len(grid)
dp = [[-1 for _ in range(m)] for _ in range(n)]
obj = solution()
x = obj.path(grid, dp)
print(x)


# 3. tabulation  TC=O(n*m)  SC=O(n*m)      (bottom up approach)

grid = [[0, 0, 0, 0], [0, 1, 0, 0], [0, 1, 1, 0], [0, 1, 0, 0]]

n = len(grid)
m = len(grid[0])
dp = [[-1 for _ in range(m)] for _ in range(n)]

dp[0][0] = 1
for i in range(n):
    for j in range(m):
        if grid[i][j] == 1:
            dp[i][j] = 0
            continue
        if i == 0 and j == 0:
            continue
        if i > 0:
            up = dp[i - 1][j]
        else:
            up = 0
        if j > 0:
            left = dp[i][j - 1]
        else:
            left = 0

        dp[i][j] = up + left


print(dp[n - 1][m - 1])


# 4. tabulation(space-optimization) TC=O(n*m
# )  SC=O(1)

grid = [[0, 0, 0, 0], [0, 1, 0, 0], [0, 1, 1, 0], [0, 1, 0, 0]]

n = len(grid)
m = len(grid[0])

prev = [0] * m
for i in range(n):
    curr = [0] * n
    for j in range(m):
        if i == 0 and j == 0:
            curr[0] = 1
        else:
            if grid[i][j] == 1:
                curr[j] = 0
                continue
            if i > 0:
                up = prev[j]
            else:
                up = 0
            if j > 0:
                left = curr[j - 1]
            else:
                left = 0
            curr[j] = up + left
    prev = curr.copy()

print(prev[n - 1])
