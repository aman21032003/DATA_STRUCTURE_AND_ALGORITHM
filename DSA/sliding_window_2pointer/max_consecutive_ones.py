# # 1. find maximum consecutive 1 in a list after converting at most k      0 into 1
# nums = [1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0]  # add 2    0  in substring and consider as 1
# maxi = 0
# k = 2
# n = len(nums)
# for i in range(n):
#     zeros = 0
#     for j in range(i, n):
#         if nums[j] == 0:
#             zeros += 1
#             if zeros > k:
#                 break
#         maxi = max(maxi, j - i + 1)
# print(maxi)
# # # TC=(n**2)=(n(n+1)/2)
# # # SC=(1)

# # 2. find maximum consecutive 1 in a list after converting at most k      0 into 1
# # using slidind window 2 pointer
# nums = [1, 1, 1, 0, 0, 1, 1, 1, 1, 1, 0]  # add 2    0  in substring and consider as 1
# n = len(nums)
# maxi = 0
# l = 0
# r = 0
# z = 0
# k = 2
# while r < n:
#     if nums[r] == 0:
#         z += 1
#     while z > k:
#         if nums[l] == 0:
#             z -= 1
#         l += 1
#     if z <= k:  # extra for optimal ko achese samjne ke liye
#         maxi = max(maxi, r - l + 1)
#     r += 1
# print(maxi)
# # TC=(2n)
# # SC=(1)

# 3. find maximum consecutive 1 in a list after converting at most k      0 into 1
# using slidind window 2 pointer
# once get the max then not decrease the lenth of window below max always try to get bigger window than max
nums = [1, 1, 1, 0, 0, 1, 1, 1, 1, 1, 0]  # add 2    0  in substring and consider as 1
n = len(nums)
maxi = 0
l = 0
r = 0
z = 0
k = 2
while r < n:
    if nums[r] == 0:
        z += 1
    if z > k:  # only change compare to above code is while is replaced wth if
        if nums[l] == 0:
            z -= 1
        l += 1
    if z <= k:
        maxi = max(maxi, r - l + 1)
    r += 1
print(maxi)
# TC=(n)
# SC=(1)
