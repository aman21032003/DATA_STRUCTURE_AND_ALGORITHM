# bubble sort
nums = [5, 8, 1, 6, 9, 2, 0, 4]
for i in range(len(nums)):
    for j in range(0, len(nums)):
        if nums[i] < nums[j]:
            nums[i], nums[j] = nums[j], nums[i]
print(nums)
# TC=O(n**2)
# SC=O(1)
