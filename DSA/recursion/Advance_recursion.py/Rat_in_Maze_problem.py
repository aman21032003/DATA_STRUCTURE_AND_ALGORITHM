# in amatrix a rat start from [0,0] rat ahs to go [3,3] by using up down left right
# but it only choose node where 1 is present it cant choose node with 0
# give all possible way in direction formate and
#  in  hexical order ==[DLRU] D should come first like that dddl,dddu
# one cell one time in a path


class solution:
    def solve(self, row, col, maze, n, path, ans, visited):

        # destination reached
        if row == n - 1 and col == n - 1:
            ans.append(path)
            return

        # Down
        if row + 1 < n and maze[row + 1][col] == 1 and visited[row + 1][col] == 0:
            visited[row][col] = 1
            self.solve(row + 1, col, maze, n, path + "D", ans, visited)
            visited[row][col] = 0

        # Left
        if col - 1 >= 0 and maze[row][col - 1] == 1 and visited[row][col - 1] == 0:
            visited[row][col] = 1
            self.solve(row, col - 1, maze, n, path + "L", ans, visited)
            visited[row][col] = 0

        # Right
        if col + 1 < n and maze[row][col + 1] == 1 and visited[row][col + 1] == 0:
            visited[row][col] = 1
            self.solve(row, col + 1, maze, n, path + "R", ans, visited)
            visited[row][col] = 0

        # Up
        if row - 1 >= 0 and maze[row - 1][col] == 1 and visited[row - 1][col] == 0:
            visited[row][col] = 1
            self.solve(row - 1, col, maze, n, path + "U", ans, visited)
            visited[row][col] = 0


def ratmaze(maze):
    n = len(maze)
    ans = []

    visited = [[0] * n for _ in range(n)]

    if maze[0][0] == 0:
        return ans

    obj = solution()

    obj.solve(0, 0, maze, n, "", ans, visited)

    return ans


maze = [[1, 0, 0, 0], [1, 1, 0, 1], [1, 1, 0, 0], [0, 1, 1, 1]]

res = ratmaze(maze)

print(res)
# # TC=O(4**(m*n))   # m=row,n=col
# # SC=O(m*n)
