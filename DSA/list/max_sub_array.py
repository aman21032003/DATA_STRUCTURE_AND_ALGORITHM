# 1. find maximum sub array
# nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
# n = len(nums)
# maxi = float("-inf")
# for i in range(n):
#     sum = 0
#     for j in range(i, n):
#         sum = sum + nums[j]
#         maxi = max(maxi, sum)
# print(maxi)
# TC=O(n*2)
# SC=O(1)
# 2. find maximum sub array (optimal)(kadan's logic)
nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
n = len(nums)
sum = 0
maxi = float("-inf")
for i in range(0, n):
    sum = sum + nums[i]
    maxi = max(maxi, sum)
    if sum < 0:
        sum = 0
print(maxi)
# TC=O(n)
# SC=O(1)
