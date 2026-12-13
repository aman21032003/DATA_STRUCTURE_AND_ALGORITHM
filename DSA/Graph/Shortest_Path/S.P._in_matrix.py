# in a matrix of 0,1 u have to go from source(i,j) to destination(i,j)
# using only 0 paths
# u can move diagonly also for every move weight 1 is consider
# return total weight eles -1 if not reachable

import sys
from collections import deque


class Solution:
    def shortestPathBinaryMatrix(self, grid: list[list[int]]) -> int:
        # Blocked start means no path
        if grid[0][0] == 1:
            return -1

        rows = len(grid)
        cols = len(grid[0])

        # distance matrix - start cell has distance 1
        distance = [[sys.maxsize for _ in range(cols)] for _ in range(rows)]
        distance[0][0] = 1

        queue = deque()
        queue.append([1, 0, 0])  # [current_dist, row, col]

        while queue:
            dist, i, j = queue.popleft()

            # 8 possible moves
            for x, y in [
                [1, 0],
                [0, -1],
                [-1, 0],
                [0, 1],
                [-1, -1],
                [-1, 1],
                [1, 1],
                [1, -1],
            ]:
                new_i, new_j = i + x, j + y

                # skip if out of bounds
                if new_i < 0 or new_i >= rows or new_j < 0 or new_j >= cols:
                    continue
                # skip if blocked
                if grid[new_i][new_j] == 1:
                    continue

                new_dist = dist + 1
                # relax distance
                if new_dist < distance[new_i][new_j]:
                    # if we reached the goal, return immediately
                    if new_i == rows - 1 and new_j == cols - 1:
                        return new_dist
                    distance[new_i][new_j] = new_dist
                    queue.append([new_dist, new_i, new_j])

        # If end cell still at ∞, no path exists
        return (
            -1
            if distance[rows - 1][cols - 1] == sys.maxsize
            else distance[rows - 1][cols - 1]
        )


# -------- FUNCTION CALL --------

grid = [[0, 0, 0], [1, 0, 0], [1, 1, 0]]

obj = Solution()

ans = obj.shortestPathBinaryMatrix(grid)

print(ans)

# TC=O(n+e) E=no.of edges   IMP
# SC=O(n)   n==v
