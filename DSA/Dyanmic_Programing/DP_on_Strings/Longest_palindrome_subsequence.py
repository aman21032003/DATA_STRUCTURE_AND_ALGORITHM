# give longest palindrome subsequences   in one string
# LCS=longest same subset from to different string having maximum length  (not requeres contineuty but in order)
# logic=>reverse the string now find LCS that gives palindrome

s1 = "aabacacaba"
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
    # no return statement requers


func(n - 1, m - 1)

res = []
i, j = m, n
while i > 0 and j > 0:
    if s1[i - 1] == s2[j - 1]:
        res.append(s1[i - 1])
        i -= 1
        j -= 1
    else:
        if dp[i][j - 1] >= dp[i - 1][j]:
            j -= 1
        else:
            i -= 1
func(n - 1, m - 1)
print("".join(res[::-1]))

# TC=O(m*n+m+n)  SC=O(m*n)
