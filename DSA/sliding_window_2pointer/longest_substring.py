# # 1. create longest substring from a given string withouth repeating any charecter and in contigous manner
# s = "cadbzabcd"
# n = len(s)
# maxi = 0
# for i in range(n):
#     my_set = set()
#     for j in range(i, n):
#         if s[j] in my_set:
#             break
#         maxi = max(maxi, j - i + 1)
#         my_set.add(s[j])

# print(maxi)
# # TC=(n**2)
# # SC=(n)

# 2. create longest substring from a given string withouth repeating any charecter and in contigous manner
# using sliding window 2 pointer
s = "cadbzabcd"
n = len(s)
dict = {}
maxi = 0
l = 0  # left
r = 0  # right
while r < n:
    if s[r] in dict:
        l = max(l, dict[s[r]] + 1)

    maxi = max(maxi, r - l + 1)
    dict[s[r]] = r
    r += 1
print(maxi)
# # TC=(n)
# # SC=(n)
