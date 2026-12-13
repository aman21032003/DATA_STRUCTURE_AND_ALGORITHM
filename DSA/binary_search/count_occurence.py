# count occurence of a element in a sortrd array
num = [1, 2, 3, 3, 3, 3, 3, 5, 6, 8, 9, 9, 10]


def lowerbound(num, target):
    n = len(num)
    lb = -1
    low = 0
    high = n - 1
    while low <= high:
        mid = (low + high) // 2
        if num[mid] >= target:
            lb = mid
            high = mid - 1
        else:
            low = mid + 1
    return lb


def upperbound(num, target):
    n = len(num)
    ub = n
    low = 0
    high = n - 1
    while low <= high:
        mid = (low + high) // 2
        if num[mid] > target:
            ub = mid
            high = mid - 1
        else:
            low = mid + 1
    return ub


target = 1
lb = lowerbound(num, target)
if lb == -1:
    print(-1)

else:
    ub = upperbound(num, target)
    print(ub - lb)
# TC=O(log2(n))
# SC=O(1)
