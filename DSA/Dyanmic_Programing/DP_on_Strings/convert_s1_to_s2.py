# convert s1 into s2
# u can perform insersion and deletion
# return min total operation of inset and del requeres

# # 3. tabulation  TC=O(n*m)  SC=O(n*m)      (bottom up approach)

s1 = "pqrs"
s2 = "pmr"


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

    return n - 2 * dp[n][m] + m


print(func(n - 1, m - 1))
