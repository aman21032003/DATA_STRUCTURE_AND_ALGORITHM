# 1. remove duplicate from sorted array
# nums = [0, 0, 1, 1, 1, 2, 3, 4, 4, 7, 9, 9, 9, 10]
# n = len(nums)
# nums = set(nums)
# nums = list(nums)
# nums.sort()
# m = len(nums)
# for i in range((n - m) + 1):
#     nums.append(float("inf"))
# print(" no. of unique elements ", m)
# print(nums)
# TC=O(n)
# SC=O(1)
# 2. remove duplicate from sorted array (diffrent method)
nums = [0, 0, 1, 1, 1, 2, 3, 4, 4, 7, 9, 9, 9, 10]
n = len(nums)
if n == 1:
    print(1)
i = 0
j = i + 1
while j < n:
    if nums[j] != nums[i]:
        i += 1
        nums[j], nums[i] = nums[i], nums[j]
    j += 1
print(i + 1)
# TC=O(n)
# SC=O(1)
