# move all zero to end of list
nums = [0, 1, 2, 3, 40, 0, 0, 5, 6, 0, 7, 8, 0, 0, 0, 0, 9, 10]
n = len(nums)
for i in range(n):
    if nums[i] == 0:
        nums.remove(nums[i])
        nums.append(0)
print(nums)
# TC=O(n)
# SC=O(1)
