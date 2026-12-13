# # u have given 2 list weight andvalue
# # u have to pick weight to get max values and picking weight limit is w

# # 1. Recursion-> TC=O(2**n)  SC=O(n)   (top down approach)
# # 2. memoization TC=O(n)  SC=O(n+n)    (top down approach)
# # 3. tabulation  TC=O(n)  SC=O(n)      (bottom up approach)
# # 4. tabulation(space-optimization) TC=O(n)  SC=O(1)
# # 5. tabulation(more-space-optimization) TC=O(n*w)  SC=O(w)


# # 1. Recursion-> TC=O(2**n)  SC=O(n)   (top down approach) # TLE error

# wt = [3, 2, 5]
# n = len(wt)
# val = [30, 40, 60]
# w = 6


# def func(index, w):
#     if index == 0:
#         if wt[index] <= w:
#             return val[index]
#         return 0

#     if wt[index] > w:
#         pick = float("-inf")
#     else:
#         pick = val[index] + func(index - 1, w - wt[index])

#     not_pick = func(index - 1, w)
#     return max(pick, not_pick)


# print(func(n - 1, w))


# # 2. memoization TC=O(n*w)  SC=O(n+n*w)    (top down approach)

# wt = [3, 2, 5]
# n = len(wt)
# val = [30, 40, 60]
# w = 6


# def func(index, w, dp):
#     if index == 0:
#         if wt[index] <= w:
#             return val[index]
#         return 0
#     if dp[index][w] != -1:
#         return dp[index][w]

#     if wt[index] > w:
#         pick = float("-inf")
#     else:
#         pick = val[index] + func(index - 1, w - wt[index], dp)

#     not_pick = func(index - 1, w, dp)
#     dp[index][w] = max(pick, not_pick)
#     return dp[index][w]


# dp = [[-1 for i in range(w + 1)] for i in range(n)]
# print(func(n - 1, w, dp))


# 3. tabulation  TC=O(n*w+w)  SC=O(n*w)      (bottom up approach)

wt = [3, 2, 5]
n = len(wt)
val = [30, 40, 60]
w = 6


dp = [[0 for i in range(w + 1)] for i in range(n)]


def func(index, w, dp):

    for w in range(w + 1):
        if wt[0] <= w:
            dp[0][w] = val[0]
    for index in range(1, n):
        for k in range(w + 1):
            if wt[index] > w:
                pick = float("-inf")
            else:
                pick = val[index] + dp[index - 1][k - wt[index]]

            not_pick = dp[index - 1][k]
            dp[index][w] = max(pick, not_pick)
    return dp[n - 1][k]


print(func(n - 1, w, dp))


# # 4. tabulation(space-optimization) TC=O(n*w)  SC=O(n*w)

wt = [3, 2, 5]
n = len(wt)
val = [30, 40, 60]
w = 6


prev = [0 for i in range(w + 1)]

for w in range(w + 1):
    if wt[0] <= w:
        prev[w] = val[0]
for index in range(1, n):
    curr = [0 for i in range(w + 1)]

    for k in range(w + 1):
        if wt[index] > w:
            pick = float("-inf")
        else:
            pick = val[index] + prev[k - wt[index]]

        not_pick = prev[k]
        curr[w] = max(pick, not_pick)
    prev = curr
print(prev[w])


# # 5. tabulation(more-space-optimization) TC=O(n*w)  SC=O(w)
# dont use curr directly update in prev

wt = [3, 2, 5]
n = len(wt)
val = [30, 40, 60]
w = 6


prev = [0 for i in range(w + 1)]

for w in range(w + 1):
    if wt[0] <= w:
        prev[w] = val[0]
for index in range(1, n):
    for k in range(w, -1, -1):
        if wt[index] > k:
            pick = float("-inf")
        else:
            pick = val[index] + prev[k - wt[index]]

        not_pick = prev[k]
        prev[k] = max(pick, not_pick)

print(prev[w])
