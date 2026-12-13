# ceil = smallest no. in array >= target    (optimal)
# floor = largest no. in array <= target
num = [3, 4, 4, 4, 8, 9, 9, 10, 12, 12, 14, 15]
target = 9
floor = -1
ceil = -1
low = 0
high = len(num) - 1
while low <= high:
    mid = (low + high) // 2
    if num[mid] == target:
        print(num[mid], num[mid])
        break
    elif num[mid] > target:
        ceil = num[mid]
        high = mid - 1
    else:
        floor = num[mid]
        low = mid + 1
else:
    print(floor, ceil)
# TC=O(log2(n))
# SC=O(1)
