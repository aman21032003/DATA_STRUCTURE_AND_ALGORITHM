# 1. in list nums numbers are given u can jump(go forward directly) less or equal to that number
# # in thi  u always  reach end give minimum count of jump  (using reccursion)
# nums = [2, 3, 1, 4, 1, 1, 1, 2]
# n = len(nums)


# def func(index, jump):
#     if index >= n - 1:
#         return jump
#     min_jump = float("inf")
#     for i in range(1, nums[index] + 1):
#         min_jump = min(min_jump, func(index + i, jump + 1))
#     return min_jump


# print(func(0, 0))
# # TC=(n**n)
# # SC=(n)# deu to function calls

# 2. in list nums numbers are given u can jump(go forward directly) less or equal to that number
# in thi  u always  reach end give minimum count of jump  (using greedy)
nums = [2, 3, 1, 4, 1, 1, 1, 2]
n = len(nums)
jump = 0
l = 0
r = 0
farthest = 0
while r < n - 1:
    for i in range(l, r + 1):
        farthest = max(farthest, i + nums[i])
    jump += 1
    l = r + 1
    r = farthest
print(jump)
# TC = O(n)
# SC = O(1)
