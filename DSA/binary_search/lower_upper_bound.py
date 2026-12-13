# 1. lower  bound
# return smallest index(i) where num[i]>=target from sorted list
# num = [1, 1, 1, 2, 3, 3, 5, 6, 7, 7, 7, 9, 12, 12, 13]
# target = 3
# n = len(num)
# lb = -1
# low = 0
# high = n - 1
# while low <= high:
#     mid = (low + high) // 2
#     if num[mid] >= target:
#         lb = mid
#         high = mid - 1
#     else:
#         low = mid + 1
# print(lb)
# TC=O(log2(n))
# SC=O(1)
# 2. upper  bound
# return smallest index(i) where num[i]<=target from sorted list
num = [1, 1, 1, 2, 3, 3, 5, 6, 7, 7, 7, 9, 12, 12, 13]
target = 1
n = len(num)
ub = -1
low = 0
high = n - 1
while low <= high:
    mid = (low + high) // 2
    if num[mid] > target:
        ub = mid
        high = mid - 1
    else:
        low = mid + 1
print(ub)
# TC=O(log2(n))
# SC=O(1)
