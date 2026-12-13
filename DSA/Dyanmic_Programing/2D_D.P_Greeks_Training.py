# Dyanmic Programing For 2D D.P.

# 1. Recursion-> TC=O(2**n)  SC=O(n)   (top down approach)
# 2. memoization TC=O(n)  SC=O(n+n)    (top down approach)
# 3. tabulation  TC=O(n)  SC=O(n)      (bottom up approach)
# 4. tabulation(space-optimization) TC=O(n)  SC=O(1)

# for every day there is 3 (n) task every task is assosiatated with some points
# u can perform a same task only alternative days find maximum point can be collected
# at a day only onetask performed

#       task0  task1  task2 ->

# day0   20     60     2

# day1   10     130   12

# 1. try to write in term of index
# 2. try all possible stuff/ways
# select max

# 1. Recursion-> TC=O(3**n)  SC=O(n)   (top down approach)

# arr = [
#     [2, 1, 2],
#     [
#         3,
#         4,
#         6,
#     ],
#     [10, 1, 6],
#     [8, 3, 7],
# ]
# # going from bottom to up


# def func(day, last):
#     if day == 0:
#         maxi = 0
#         for i in range(3):
#             if i != last:
#                 maxi = max(maxi, arr[day][i])
#         return maxi

#     maxi = 0
#     for i in range(3):
#         if i != last:
#             maxi = max(maxi, arr[day][i] + func((day - 1), i))

#     return maxi


# n = len(arr)
# print(func(n - 1, 3))

# 2. memoization TC=O(4*3*n)  SC=O(4n+n)    (top down approach)


# arr = [
#     [2, 1, 2],
#     [
#         3,
#         4,
#         6,
#     ],
#     [10, 1, 6],
#     [8, 3, 7],
# ]
# # going from bottom to up


# def func(day, last, dp):
#     if day == 0:
#         maxi = 0
#         for i in range(3):
#             if i != last:
#                 maxi = max(maxi, arr[day][i])
#         return maxi

#     if dp[day][last] != -1:
#         return dp[day][last]
#     maxi = 0
#     for i in range(3):
#         if i != last:
#             maxi = max(maxi, arr[day][i] + func((day - 1), i, dp))
#     dp[day][last] = maxi
#     return dp[day][last]


# n = len(arr)
# dp = [[-1] * 4 for _ in range(n)]
# print(func(n - 1, 3, dp))

# 3. tabulation  TC=O(4*3*n)  SC=O(4n)      (bottom up approach)

arr = [
    [2, 1, 2],
    [
        3,
        4,
        6,
    ],
    [10, 1, 6],
    [8, 3, 7],
]
n = len(arr)

dp = [[-1] * 4 for _ in range(n)]
dp[0][0] = max(arr[0][1], arr[0][2])
dp[0][1] = max(arr[0][0], arr[0][2])
dp[0][2] = max(arr[0][0], arr[0][1])
dp[0][3] = max(arr[0][0], arr[0][1], arr[0][2])
for day in range(1, n):
    for last in range(4):
        maxi = 0
        for i in range(3):
            if i != last:
                maxi = max(maxi, arr[day][i] + dp[day - 1][i])
        dp[day][last] = maxi


print(dp[n - 1][3])


# 4. tabulation(space-optimization) TC=O(4*3*n)  SC=O(1)

arr = [
    [2, 1, 2],
    [
        3,
        4,
        6,
    ],
    [10, 1, 6],
    [8, 3, 7],
]
n = len(arr)

prev = [-1] * 4
prev[0] = max(arr[0][1], arr[0][2])
prev[1] = max(arr[0][0], arr[0][2])
prev[2] = max(arr[0][0], arr[0][1])
prev[3] = max(arr[0][0], arr[0][1], arr[0][2])

for day in range(1, n):
    curr = [0] * 4
    for last in range(4):
        maxi = 0
        for i in range(3):
            if i != last:
                maxi = max(maxi, arr[day][i] + prev[i])
        curr[last] = maxi
    prev = curr.copy()

print(prev[3])
