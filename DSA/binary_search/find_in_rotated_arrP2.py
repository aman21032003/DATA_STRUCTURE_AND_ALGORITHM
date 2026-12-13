# 1. find a number in a rotated sorted array duplicate element allowed
# if found return true else return false
num = [10, 11, 11, 12, 12, 13, 13, 13, 1, 2, 3, 4]
target = 111
index = -1
low = 0
high = len(num) - 1
while low <= high:
    mid = (low + high) // 2
    if num[mid] == target:
        index = mid
        print("true")
        break
    if num[low] == num[mid] == num[high]:
        low += 1
        high -= 1
        continue

    if num[mid] <= num[high]:
        if num[mid] <= target <= num[high]:
            low = mid + 1
        else:
            high = mid - 1
    else:
        if num[low] <= target <= num[mid]:
            high = mid - 1
        else:
            low = mid + 1
else:
    print("false")
# TC=O(log2(n))# average
# TC=O(n/2)    # worst
# SC=O(1)
