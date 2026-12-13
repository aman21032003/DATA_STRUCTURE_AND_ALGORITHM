# 1. merge two sorted array
# num1 = [1, 1, 1, 2, 4, 6, 7]
# num2 = [1, 2, 3, 6, 7, 8, 9, 10]
# n = len(num1)
# m = len(num2)
# res = []
# for i in num1:
#     if i in res:
#         pass
#     else:
#         res.append(i)
# for j in num2:
#     if j in res:
#         pass
#     else:
#         res.append(j)
# res.sort()

# print(res)

# 2. merge two sorted array (dont use sort() function)
num1 = [0, 1, 1, 1, 2, 4, 6, 7]
num2 = [1, 2, 3, 6, 7, 8, 9, 10]
n = len(num1)
m = len(num2)
res = []
i = 0
j = 0
while i < n and j < m:
    if num1[i] <= num2[j]:
        if len(res) == 0 or res[-1] != num1[i]:
            res.append(num1[i])
        i += 1
    else:
        if len(res) == 0 or res[-1] != num2[j]:
            res.append(num2[j])
        j += 1

while i < n:
    if len(res) == 0 or res[-1] != num1[i]:
        res.append(num1[i])
    i += 1

while j < m:
    if len(res) == 0 or res[-1] != num2[j]:
        res.append(num2[j])
    j += 1
print(res)
# TC=O(m+n)
# SC=O(m+n)
