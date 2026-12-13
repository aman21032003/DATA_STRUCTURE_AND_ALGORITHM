# divide a set into 2 subset with minimal difference and return difference
# # 3. tabulation  TC=O(n*target+2n)  SC=O(n*target)      (bottom up approach)

nums = [5, 4, 9, 1, 3, 7, 2]
n = len(nums)
target = 6


dp = [[False for i in range(target + 1)] for i in range(n)]
total = sum(nums)
for index in range(n):
    dp[index][0] = True
if nums[0] <= target:
    dp[0][nums[0]] = True

for index in range(1, n):
    for total in range(target + 1):
        if nums[index] > total:
            pick = False
        else:
            pick = dp[index - 1][total - nums[index]]
        not_pick = dp[index - 1][total]
        dp[index][total] = pick or not_pick

min_diff = float("inf")
for s1 in range(total + 1):
    if dp[n - 1][s1] == True:
        s2 = total - s1
        min_diff = min(min_diff, abs(s1 - s2))
print(min_diff)
