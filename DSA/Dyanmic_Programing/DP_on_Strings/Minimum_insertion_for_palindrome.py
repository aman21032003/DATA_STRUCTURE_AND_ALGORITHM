# string is given try to make it a plindrom by addind minimum character return min number
# logic=>reverse the string now find LCS that gives palindrome
# logic=> min no. = length of string - LPS

s1 = "abca"
s2 = s1[::-1]  # revers the string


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
    return len(s1) - dp[n][m]


print(func(n - 1, m - 1))
