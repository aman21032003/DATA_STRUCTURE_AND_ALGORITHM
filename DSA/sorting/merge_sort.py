# merge sort
nums = [3, 0, 7, 8, 9, 10, 1, 2, 4, 1, 5, 2, 6, 4]
n = len(nums)


# dividing the input list(array)
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left_arr = arr[:mid]
    right_arr = arr[mid:]
    left = merge_sort(left_arr)
    right = merge_sort(right_arr)
    return merge(left, right)


# merging two sorted array(list)
def merge(left, right):
    result = []
    m = len(right)
    n = len(left)
    i, j = 0, 0
    while i < n and j < m:
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    if i < n:
        while i < n:
            result.append(left[i])
            i += 1
    if j < m:
        while j < m:
            result.append(right[j])
            j += 1
    return result


print(merge_sort(nums))
# TC=O(n*log2(n))
# SC=O(n)
