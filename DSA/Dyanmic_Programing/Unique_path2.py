# in a matrix of 0 1 find no. of path to reach end only go with 0

# 1. Recursion-> TC=O(2**n)  SC=O(n)   (top down approach)
# 2. memoization TC=O(n)  SC=O(n+n)    (top down approach)
# 3. tabulation  TC=O(n)  SC=O(n)      (bottom up approach)
# 4. tabulation(space-optimization) TC=O(n)  SC=O(1)

# 1. Recursion-> TC=O(2**n)  SC=O(n)   (top down approach)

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
