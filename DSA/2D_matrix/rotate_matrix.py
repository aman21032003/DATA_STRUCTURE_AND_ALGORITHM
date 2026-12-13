# # 1. rotate  2D matrix by 90 degree
# mat = [
#     [1, 1, 1, 1],  # 00 01 02 03     30 20 10 00
#     [2, 2, 2, 2],  # 10 11 12 13     31 21 11 01
#     [3, 3, 3, 3],  # 20 21 22 23     32 22 12 02
#     [4, 4, 4, 4],  # 30 31 32 33     33 23 13 03
# ]
# r = len(mat)
# n = r
# c = len(mat[0])
# res = [[0 for _ in range(n)] for _ in range(n)]
# for i in range(r):
#     for j in range(c):
#         res[j][(n - 1) - i] = mat[i][j]
# for i in range(c):
#     for j in range(r):
#         print(res[i][j], end=" ")
#     print()
# # TC=O(n*2)
# # SC=O(n*2)
# 2. rotate  2D matrix by 90 degree
mat = [
    [1, 1, 1, 1],  # 00 01 02 03     30 20 10 00
    [2, 2, 2, 2],  # 10 11 12 13     31 21 11 01
    [3, 3, 3, 3],  # 20 21 22 23     32 22 12 02
    [4, 4, 4, 4],  # 30 31 32 33     33 23 13 03
]
r = len(mat)
n = r
c = len(mat[0])
for i in range(n - 1):  # used to transpose
    for j in range(i + 1, n):
        mat[i][j], mat[j][i] = mat[j][i], mat[i][j]
for i in range(n):  # used to revers
    mat[i].reverse()
for i in range(c):  # trapose + revers = answer
    for j in range(r):
        print(mat[i][j], end=" ")
    print()
# # TC=O(n*2)
# # SC=O(1)
