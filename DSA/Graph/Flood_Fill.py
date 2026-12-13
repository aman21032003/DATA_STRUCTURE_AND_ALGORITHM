# # 1. in 2d matri(image) random colour is given in form of number (DFS= work continiously)
# # 1=red  2=blu  3=green etc
# # colour  and starting index (srow,scolumn) is given
# # change the colour of starting index with given colour
# # then change all same colour as  prevous colour at staring index with given colour
# # changing occurs at a time up down left and right
# # return last updated matrix
# def dfs(image, r, c, old, color):
#     n = len(image)
#     m = len(image[0])

#     if r < 0 or r >= n or c < 0 or c >= m:
#         return

#     if image[r][c] != old:
#         return

#     image[r][c] = color

#     dfs(image, r + 1, c, old, color)
#     dfs(image, r - 1, c, old, color)
#     dfs(image, r, c + 1, old, color)
#     dfs(image, r, c - 1, old, color)


# def floodFill(image, sr, sc, color):
#     old = image[sr][sc]

#     if old == color:
#         return image

#     dfs(image, sr, sc, old, color)

#     return image


# image = [[1, 1, 1], [1, 1, 0], [1, 0, 1]]

# print(floodFill(image, 1, 1, 2))

# # TC=O(4*(R*C))
# # SC=O(2*(R*C))

# 2. in 2d matri(image) random colour is given in form of number (BFS= work one by one)
# 1=red  2=blu  3=green etc
# colour  and starting index (srow,scolumn) is given
# change the colour of starting index with given colour
# then change all same colour as  prevous colour at staring index with given colour
# changing occurs at a time up down left and right
# return last updated matrix
from collections import deque


def bfs(image, sr, sc, old, color):
    n = len(image)
    m = len(image[0])

    q = deque()
    q.append((sr, sc))

    image[sr][sc] = color

    while q:
        r, c = q.popleft()

        # down
        if r + 1 < n and image[r + 1][c] == old:
            image[r + 1][c] = color
            q.append((r + 1, c))

        # up
        if r - 1 >= 0 and image[r - 1][c] == old:
            image[r - 1][c] = color
            q.append((r - 1, c))

        # right
        if c + 1 < m and image[r][c + 1] == old:
            image[r][c + 1] = color
            q.append((r, c + 1))

        # left
        if c - 1 >= 0 and image[r][c - 1] == old:
            image[r][c - 1] = color
            q.append((r, c - 1))


def floodFill(image, sr, sc, color):
    old = image[sr][sc]

    if old == color:
        return image

    bfs(image, sr, sc, old, color)

    return image


image = [[1, 1, 1], [1, 1, 0], [1, 0, 1]]

print(floodFill(image, 1, 1, 2))


# # TC=O(4*(R*C))
# # SC=O(2*(R*C))
