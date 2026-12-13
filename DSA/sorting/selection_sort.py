# 1. selction sort
# nums = [5, 7, 8, 4, 1, 6, 9, 2, 0, 3]

# for i in range(0, len(nums)):
#     min = nums[i]
#     for j in range(0, len(nums)):
#         if min < nums[j]:
#             min, nums[j] = nums[j], min

#     nums[i] = min
# print(nums)
# TC=O(n**2)
# SC=O(1)
# 2. selection sort using function
nums = [5, 7, 8, 4, 1, 6, 9, 2, 0, 3]
n = len(nums)


def selection_sort(nums):
    n = len(nums)
    for i in range(0, n):
        min_index = i
        for j in range(i + 1, n):
            if nums[j] < nums[min_index]:
                min_index = j
                nums[i], nums[min_index] = nums[min_index], nums[i]

    print(nums)


selection_sort(nums)
# TC=O(n**2)
# SC=O(1)
