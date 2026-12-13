# quick sort
# pick a pivot( any element use first elment) and put in right place in list (array)
nums = [4, 1, 7, 6, 3, 2, 8]


def partition(nums, low, high):
    pivot = nums[low]
    i = low
    j = high
    while i < j:
        while i <= high - 1 and nums[i] <= pivot:
            i += 1
        while j >= low + 1 and nums[j] >= pivot:
            j -= 1
        if i < j:
            nums[i], nums[j] = nums[j], nums[i]

    nums[low], nums[j] = nums[j], nums[low]
    return j


def quick_sort(nums, low, high):
    if low < high:
        p_index = partition(nums, low, high)
        # index of pivot which get correctly placed
        quick_sort(nums, low, p_index - 1)
        quick_sort(nums, p_index + 1, high)


n = len(nums)
quick_sort(nums, 0, n - 1)
print(nums)
# best and average case
# TC=O(n*logn)
# SC=O(1)

# worst case # if the all in put is same than its gives worst case
# TC=O(n*2)
# SC=O(1)
