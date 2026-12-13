# give the index where the target is should be inserted in sorted arr
# all element is sorted and unique
num = [1, 3, 4, 5, 8, 9, 14, 15, 19, 20, 21]
n = len(num)
target = 3
low = 0
high = n - 1
lb = -1
while low <= high:
    mid = (low + high) // 2
    if target <= num[mid]:
        lb = mid
        high = mid - 1
    else:
        low = mid + 1
print(lb)
# TC=O(log2(n))
# SC=O(1)
