# find minimum in a sorted array
num = [4, 5, 6, 7, 0, 1, 2]
n = len(num)
low = 0
high = n - 1
target = 1
mini = float("inf")
while low <= high:
    mid = (low + high) // 2
    if num[mid] <= num[high]:
        mini = min(num[mid], mini)
        high = mid - 1
    else:
        mini = min(num[mid], mini)
        low = mid + 1
print(mini)
# TC=O(log2(n))
# SC=O(1)
