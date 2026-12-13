# 1. from the array give two numbers position which gives sum equal to given input
# only one element at atime
# nums = [5, 9, 1, 2, 4, 15, 6, 3]
# target = 20
# n = len(nums)
# for i in range(n):
#     for j in range(i + 1, n):
#         if nums[i] + nums[j] == target:
#             print(i, j)
# TC=O(n*(n+1)/2)
# SC=O(1)
# 2.  from the array give two numbers position which gives sum equal to given input (optimal)
# only one element at atime
nums = [5, 9, 1, 2, 4, 15, 6, 3]
target = 13
n = len(nums)
dict = {}
for i in range(n):
    remaining = target - nums[i]
    if remaining in dict:
        print(dict[remaining], i)
    dict[nums[i]] = i
# TC=O(n)
# SC=O(n)
