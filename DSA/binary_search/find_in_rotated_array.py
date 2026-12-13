# 1. find a number in a rotated sorted array all are unique element
# num = [11, 15, 20, 1, 4, 5, 6, 8, 9, 10]
# target = 80
# index = -1
# for i in range(len(num)):
#     if num[i] == target:
#         index = i
#         print(index)
#         break
# else:
#     print(index)
# TC=O(n)
# SC=O(1)
# 2. find a number in a rotated sorted array all are unique element(optimal)
num = [11, 15, 20, 1, 4, 5, 6, 8, 9, 10]
target = 8
index = -1
low = 0
high = len(num) - 1
while low <= high:
    mid = (low + high) // 2
    if num[mid] == target:
        index = mid
        print(index)
        break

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
    print(index)
# TC=O(log2(n))
# SC=O(1)
