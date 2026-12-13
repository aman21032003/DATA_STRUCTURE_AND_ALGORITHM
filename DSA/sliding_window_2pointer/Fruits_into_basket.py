# # 1.in a list different number means different fruit
# # u have to pick any and only 2 type  fruits
# # in a continious manner how many fruits can be picked
# nums = [3, 3, 3, 1, 2, 1, 1, 2, 3, 3, 4]
# n = len(nums)
# maxi = 0
# k = 2
# for i in range(n):
#     my_set = set()
#     for j in range(i, n):
#         my_set.add(nums[j])
#         if len(my_set) > k:
#             break
#         maxi = max(maxi, j - i + 1)
# print(maxi)
# # # # TC=(n**2)=(n(n+1)/2)
# # # # SC=(1) # length of set <3 always

# # 2.in a list different number means different fruit (sliding window 2pointer)
# # u have to pick any and only 2 type  fruits
# # in a continious manner how many fruits can be picked
# nums = [3, 3, 3, 1, 2, 1, 1, 2, 3, 3, 4]
# n = len(nums)
# maxi = 0
# k = 2
# l = 0
# r = 0
# dic = {}
# while r < n:
#     dic[nums[r]] = dic.get(nums[r], 0) + 1
#     while len(dic) > k:
#         dic[nums[l]] -= 1
#         if dic[nums[l]] == 0:
#             del dic[nums[l]]
#         l += 1
#     if len(dic) <= k:
#         maxi = max(maxi, r - l + 1)
#     r += 1
# print(maxi)
# # TC=(2n)
# # SC=(3)

# 2.in a list different number means different fruit (sliding window 2pointer)
# u have to pick any and only 2 type  fruits
# in a continious manner how many fruits can be picked
nums = [3, 3, 3, 1, 2, 1, 1, 2, 3, 3, 4]
n = len(nums)
maxi = 0
k = 2
l = 0
r = 0
dic = {}
while r < n:
    dic[nums[r]] = dic.get(nums[r], 0) + 1
    if len(dic) > k:  # only while is changed into if
        dic[nums[l]] -= 1
        if dic[nums[l]] == 0:
            del dic[nums[l]]
        l += 1
    if len(dic) <= k:
        maxi = max(maxi, r - l + 1)
    r += 1
print(maxi)
# TC=(n)
# SC=(k+1)
