# # 2D matrix intro or 2D list
# nums = [[5, 20, 3], [7, -10, 9], [1, -52, 6]]
# row = len(nums)
# col = len(nums[0])
# # for iteration  i==row ,column==j
# for i in range(row):
#     for j in range(col):
#         print(nums[i][j], end=" ")  # gives index of matrix like 00 01 02 10 11 12 20 21
#     print()  # gives matrix

# # 1. print upper triangler matrix the input matrix is gven
# nums = [[5, 20, 3], [7, -10, 9], [1, -52, 6]]
# row = len(nums)
# col = len(nums[0])
# for i in range(row):
#     for j in range(col):
#         if j < i:
#             nums[i][j] = 0 # main code  1.a for lower i<j  1.b for diagonal elemen i=j

#         print(nums[i][j], end=" ")
#     print()
# #TC=O(n)
# # SC=O(1)
# 2. print transpose of a matrix the input matrix is gven
nums = [[5, 2, 3], [7, 0, 9], [1, 4, 6]]
row = len(nums)
col = len(nums[0])
res = [[0] * row for _ in range(col)]  # gives [[0,0],[0,0],[0,0]]
for i in range(row):
    for j in range(col):
        res[j][i] = nums[i][j]
for i in range(col):
    for j in range(row):
        print(res[i][j], end=" ")
    print()
print(res)  # to print directly
# TC=O(n*2)
# SC=O(n)
