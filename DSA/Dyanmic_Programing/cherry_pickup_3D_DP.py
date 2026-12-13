#  3D D.P.

# in a matrix values are given two robot travel from up to down in matrix
# find maximum value collected by both robot
# both robot cant coollect value from same element if only one robot should coolect that element
# only move is leftdiagonal down down right diagonal down
# Robot #1 is located at the top-left corner (0, 0), and
# Robot #2 is located at the top-right corner (0, cols - 1).

# # 1. Recursion-> TC=O(2**n)  SC=O(n)   (top down approach)
# # 2. memoization TC=O(n)  SC=O(n+n)    (top down approach)
# # 3. tabulation  TC=O(n)  SC=O(n)      (bottom up approach)
# # 4. tabulation(space-optimization) TC=O(n)  SC=O(1)

# 1. Recursion-> TC=O(3**(2r))  SC=O(2r)   (top down approach)

nums = [[3, 1, 1], [2, 5, 1], [1, 5, 5], [2, 1, 1]]
r = len(nums)
c = len(nums[0])


def func(i, j1, j2):  # both robot move on same roew evey time
    if j1 < 0 or j2 < 0 or j1 >= c or j2 >= c:
        return float("-inf")
    if i == r - 1:
        if j1 == j2:
            return nums[i][j1]
        return nums[i][j1] + nums[i][j2]
    maxi = 0
    for new_j1 in range(-1, 2):
        for new_j2 in range(-1, 2):
            if j1 == j2:
                ans = nums[i][j1] + func(i + 1, j1 + new_j1, j2 + new_j2)
            else:
                ans = nums[i][j1] + nums[i][j2] + func(i + 1, j1 + new_j1, j2 + new_j2)
            maxi = max(maxi, ans)
    return maxi


print(func(0, 0, c - 1))


# # 2. memoization TC=O(9*r*c*c)  SC=O(r*c+r)    (top down approach)


nums = [[3, 1, 1], [2, 5, 1], [1, 5, 5], [2, 1, 1]]
r = len(nums)
c = len(nums[0])


def func(i, j1, j2, dp):  # both robot move on same roew evey time
    if j1 < 0 or j2 < 0 or j1 >= c or j2 >= c:
        return float("-inf")
    if i == r - 1:
        if j1 == j2:
            return nums[i][j1]
        return nums[i][j1] + nums[i][j2]
    if dp[i][j1][j2] != -1:
        return dp[i][j1][j2]
    maxi = 0
    for new_j1 in range(-1, 2):
        for new_j2 in range(-1, 2):
            if j1 == j2:
                ans = nums[i][j1] + func(i + 1, j1 + new_j1, j2 + new_j2, dp)
            else:
                ans = (
                    nums[i][j1]
                    + nums[i][j2]
                    + func(i + 1, j1 + new_j1, j2 + new_j2, dp)
                )
            maxi = max(maxi, ans)
            dp[i][j1][j2] = maxi
    return dp[i][j1][j2]


dp = [[[-1 for i in range(c)] for j1 in range(c)] for j2 in range(r)]
print(func(0, 0, c - 1, dp))

# # 3. tabulation  TC=O(9*r*c*c)  SC=O(r*c*c)      (bottom up approach) # not imp
# # 4. tabulation(space-optimization) TC=O(n)  SC=O(1) # not imp
