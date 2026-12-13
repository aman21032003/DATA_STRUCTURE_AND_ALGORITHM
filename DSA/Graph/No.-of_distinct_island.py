# 1. in a matrix 1 and 0 is given 0=sea 1=land outside matrix is sea (using DFS)
# island=surrounded by sea
# count no. of distint (shape should be different)
#  island if grp of land is surrounded by sea then count then as 1
# logic for distinct shape == if in a shape three land is there the first one is base
# subtract all three points(land )with coorduinate of base then store in a set


class Solution:
    # Depth-First Search to collect all cells of one island
    def dfs(self, r, c, base_r, base_c, shape, visited, rows, cols, grid):
        visited[r][c] = 1  # mark current cell
        shape.append((r - base_r, c - base_c))  # store relative offset

        # four possible directions: up, left, down, right
        for x, y in [(-1, 0), (0, -1), (1, 0), (0, 1)]:
            new_i, new_j = r + x, y + c
            # skip if out of bounds
            if new_i < 0 or new_j < 0 or new_i >= rows or new_j >= cols:
                continue
            # skip water
            if grid[new_i][new_j] == 0:
                continue
            # skip already visited land
            if visited[new_i][new_j] == 1:
                continue
            # explore next land cell
            self.dfs(new_i, new_j, base_r, base_c, shape, visited, rows, cols, grid)

    # main function
    def countDistinctIslands(self, grid):
        rows = len(grid)
        cols = len(grid[0])
        visited = [[0 for _ in range(cols)] for _ in range(rows)]
        unique_islands = set()  # will store unique shapes

        for r in range(rows):
            for c in range(cols):
                # start DFS only on unvisited land
                if grid[r][c] == 1 and visited[r][c] == 0:
                    shape = []  # list to hold current shape
                    self.dfs(r, c, r, c, shape, visited, rows, cols, grid)
                    unique_islands.add(tuple(shape))  # add shape to set
        return len(unique_islands)  # number of distinct shapes


grid = [[1, 1, 0, 1, 1], [1, 1, 0, 0, 0], [0, 0, 0, 0, 0], [1, 1, 0, 1, 1]]

obj = Solution()

ans = obj.countDistinctIslands(grid)

print(ans)
# TC=O((R*C))
# SC=O((R*C))
