# give longest common subsequences length  in between 2 strings
# LCS=longest same subset from to different string havingmaximum length  (not requeres contineuty but in order)

# # 1. Recursion-> TC=O(2**n)  SC=O(n)   (top down approach)
# # 2. memoization TC=O(n)  SC=O(n+n)    (top down approach)
# # 3. tabulation  TC=O(n)  SC=O(n)      (bottom up approach)
# # 4. tabulation(space-optimization) TC=O(n)  SC=O(1)
# # 5. tabulation(more-space-optimization) TC=O(n*w)  SC=O(w)

# # 1. Recursion-> TC=O((2**n)*(2**m))  SC=O(m+n)   (top down approach) #TLE error

s1 = "acd"
s2 = "ced"

n = len(s1)
m = len(s2)


def func(index1, index2):
    if index1 < 0 or index2 < 0:
        return 0
    if s1[index1] == s2[index2]:
        return 1 + func(index1 - 1, index2 - 1)
    return max(func(index1 - 1, index2), func(index1, index2 - 1))


print(func(n - 1, m - 1))

# # 2. memoization TC=O(2**n)  SC=O(n*m+m+n)    (top down approach)

s1 = "acd"
s2 = "ced"

n = len(s1)
m = len(s2)


def func(index1, index2):
    if index1 < 0 or index2 < 0:
        return 0
    if dp[index1][index2] != -1:
        return dp[index1][index2]
    if s1[index1] == s2[index2]:
        return 1 + func(index1 - 1, index2 - 1)
    dp[index1][index2] = max(func(index1 - 1, index2), func(index1, index2 - 1))
    return dp[index1][index2]


dp = [[-1 for i in range(m)] for i in range(n)]
print(func(n - 1, m - 1))

# # 3. tabulation  TC=O(n*m)  SC=O(n*m)      (bottom up approach)

s1 = "acd"
s2 = "ced"

n = len(s1)
m = len(s2)

dp = [[-1 for i in range(m + 1)] for i in range(n + 1)]  # shifting is done


def func(index1, index2):
    for index2 in range(m + 1):
        dp[0][index2] = 0
    for index1 in range(n + 1):
        dp[index1][0] = 0

    for index1 in range(1, n + 1):
        for index2 in range(1, m + 1):

            if s1[index1 - 1] == s2[index2 - 1]:
                dp[index1][index2] = 1 + dp[index1 - 1][index2 - 1]
            else:
                dp[index1][index2] = max(dp[index1 - 1][index2], dp[index1][index2 - 1])

    return dp[n][m]


print(func(n - 1, m - 1))


# # 4. tabulation(space-optimization) TC=O(nn*m)  SC=O(2m)

s1 = "acd"
s2 = "ced"

n = len(s1)
m = len(s2)


def func(index1, index2):
    prev = [-1 for i in range(m + 1)]
    for index2 in range(m + 1):
        prev[index2] = 0
    # for index1 in range(n + 1):
    #     dp[index1][0] = 0

    for index1 in range(1, n + 1):
        curr = [-1 for i in range(m + 1)]
        curr[0] = 0
        for index2 in range(1, m + 1):

            if s1[index1 - 1] == s2[index2 - 1]:
                curr[index2] = 1 + prev[index2 - 1]
            else:
                curr[index2] = max(prev[index2], curr[index2 - 1])
        prev = curr
    return prev[m]


print(func(n - 1, m - 1))
