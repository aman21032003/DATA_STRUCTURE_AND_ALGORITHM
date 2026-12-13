# give lenght of longest common substring  in between 2 strings
# LCS=longest same subset from to different string having maximum length  (requeres contineuty and in order)


s1 = "abccd"
s2 = "abced"

n = len(s1)
m = len(s2)

dp = [[-1 for i in range(m + 1)] for i in range(n + 1)]  # shifting is done


def func(index1, index2):
    maxi = 0
    for index2 in range(m + 1):
        dp[0][index2] = 0
    for index1 in range(n + 1):
        dp[index1][0] = 0

    for index1 in range(1, n + 1):
        for index2 in range(1, m + 1):

            if s1[index1 - 1] == s2[index2 - 1]:
                dp[index1][index2] = 1 + dp[index1 - 1][index2 - 1]
                maxi = max(maxi, dp[index1][index2])
            else:
                dp[index1][index2] = 0
    return maxi


print(func(n - 1, m - 1))
# TC=O(m*n)  SC=O(m*n)
