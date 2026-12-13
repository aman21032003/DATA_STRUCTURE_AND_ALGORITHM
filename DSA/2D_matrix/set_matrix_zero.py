# 1. if a 0 peresent in matrix make  all elements of row and column 0 which containing the 0

mat = [
    [7, 9, 2, 3],
    [20, 8, 0, 10],
    [
        29,
        0,
        10,
        5,
    ],
    [4, 14, 6, 7],
]
row = len(mat)
col = len(mat[0])
dict = {}
for i in range(row):
    for j in range(col):
        if mat[i][j] == 0:
            dict[i] = j
for i, j in dict.items():
    for a in range(row):
        mat[a][j] = "0"
    for b in range(col):
        mat[i][b] = "0"
for i in range(col):
    for j in range(row):
        print(mat[i][j], end=" ")
    print()
# TC=O(r*c)
# SC=O(r*c)
# 2. if a 0 peresent in matrix make  all elements of row and column 0 which containing the 0
# ( optimal )
mat = [
    [7, 9, 2, 3],
    [20, 8, 0, 10],
    [
        29,
        0,
        10,
        5,
    ],
    [4, 14, 6, 7],
]
r = len(mat)
c = len(mat[0])
rowtrack = [0 for _ in range(r)]
coltrack = [0 for _ in range(c)]
for i in range(r):
    for j in range(c):
        if mat[i][j] == 0:
            rowtrack[i] = -1
            coltrack[j] = -1
for i in range(r):
    for j in range(c):
        if rowtrack[i] == -1 or coltrack[j] == -1:
            mat[i][j] = 0
for i in range(r):
    for j in range(c):
        print(mat[i][j], end=" ")
    print()
# TC=O(r*c)
# SC=O(r*c)
