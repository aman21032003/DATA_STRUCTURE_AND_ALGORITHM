# there is different card (number) in list pick k no. of card to get max
# always first or last last number should be in ans ,ans should be continous manner
nums = [1, 2, 3, 4, 5, 6, 1]
n = len(nums)
maxi = 0
k = 3
left_sum = 0
right_sum = 0
if n == k:
    print(sum(nums))
for i in range(k):
    left_sum += nums[i]
maxi = left_sum
print(maxi)
r = n - 1
for i in range(k - 1, -1, -1):
    left_sum -= nums[i]
    right_sum += nums[r]
    maxi = max(maxi, left_sum + right_sum)
    r -= 1
print(maxi)
# TC=(2n)
# SC=(1)
