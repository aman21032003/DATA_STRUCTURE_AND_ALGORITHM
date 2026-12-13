# use binary search to find a number in a sorted list
num = [2, 4, 6, 7, 9, 11, 18, 19]
target = 10


def binary(num, target):
    n = len(num)
    low = 0
    high = n - 1
    while low <= high:
        mid = (high + low) // 2
        if target == num[mid]:
            return mid
        elif target < num[mid]:
            high = mid - 1
        elif target > num[mid]:
            low = mid + 1
    return print("not in list")


print(binary(num, target))
# TC=O(log2(n))
# SC=O(1)
