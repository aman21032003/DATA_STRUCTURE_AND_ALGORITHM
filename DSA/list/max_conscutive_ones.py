# find max consecutive ones in a array
nums = [1, 1, 0, 1, 0, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1]
n = len(nums)
c = 0
max_count = 0
for i in range(n):
    if nums[i] == 1:
        c += 1
    else:
        max_count = max(c, max_count)
        c = 0
m = max(c, max_count)  # if the last element of the array is 1
print(m)
# TC=O(n)
# SC=O(1)
