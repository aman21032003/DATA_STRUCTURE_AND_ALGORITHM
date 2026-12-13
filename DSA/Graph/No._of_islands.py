# 1. in a matrix 1 and 0 is given 0=sea 1=land outside matrix is sea (BFS can be done by DFS)
# island=surrounded by sea
# count no. of island if grp of land is surrounded by sea then count then as 1

from collections import deque


class Solution:
    def bfs(self, i, j, visited, grid):
        rows = len(grid)
        cols = len(grid[0])
        queue = deque()
        queue.append((i, j))
        visited[i][j] = 1  # mark start cell

        while len(queue) != 0:
            x, y = queue.popleft()
            # explore 4-directional neighbours
            for xx, yy in [(-1, 0), (0, -1), (0, 1), (1, 0)]:
                new_i, new_j = x + xx, y + yy
                # skip out-of-bounds
                if new_i < 0 or new_j < 0 or new_i >= rows or new_j >= cols:
                    continue
                # skip water
                if grid[new_i][new_j] == "0":
                    continue
                # skip already-seen land
                if visited[new_i][new_j] == 1:
                    continue
                visited[new_i][new_j] = 1
                queue.append((new_i, new_j))

    def numIslands(self, grid: list[list[str]]) -> int:
        count = 0
        rows = len(grid)
        cols = len(grid[0])
        visited = [[0 for _ in range(cols)] for _ in range(rows)]

        for r in range(rows):
            for c in range(cols):
                # new island found
                if grid[r][c] == "1" and visited[r][c] == 0:
                    count += 1
                    self.bfs(r, c, visited, grid)  # flood-fill it
        return count


from typing import List

grid = [
    ["1", "1", "0", "0", "1"],
    ["1", "1", "0", "0", "0"],
    ["0", "0", "1", "0", "0"],
    ["0", "0", "0", "1", "1"],
]

obj = Solution()

ans = obj.numIslands(grid)

print(ans)
# TC = O(R × C)
# SC = O(R × C)
