# Hashing=prestoring values into some datastructure like list/dictionary/set and then fetching it
# checking elemnt of m list are in n list with their count (gives the TLE error because it can
# take 10**16 opration
# constrains (rules)
# 1.value in between 1 to 10
# n and m can have 10**8 element
# n = [5, 3, 2, 2, 1, 5, 5, 7, 5, 10]
# m = [10, 111, 1, 9, 5, 67, 2]
# c = 0
# for i in m:
#     for j in n:
#         if i == j:
#             c += 1
#     print(i, c)
#     c = 0
# TC=o(n+m)
# SC=o(1)
# solving above problem by using hashing (not gives TLE error because operation are in range of 10**8)
# (use hashing only if constrain is given)
n = [5, 3, 2, 2, 1, 5, 5, 7, 5, 10]
m = [10, 111, 1, 9, 5, 67, 2]
hash_list = [0] * 11  # makes list of length 11 with all value 0
for num in n:
    hash_list[num] += 1
for num in m:
    if num < 1 or num > 10:
        print(num, 0)
    else:
        print(num, hash_list[num])
# TC=o(n)
# SC=o(10)
