# give the first and last occurence of an number from an sorted array
num = [1, 2, 3, 3, 3, 3, 3, 5, 6, 8, 9, 9, 10]
target = 0
n = len(num)
low = 0
high = n - 1
first = -1
last = -1
index = -1
while low <= high:
    mid = (low + high) // 2
    if num[mid] == target:
        index = mid
        first = mid
        break
    elif num[mid] > target:

        high = mid - 1
    else:
        low = mid + 1

while num[index - 1] == target:
    first = index - 1
    index -= 1
while index < n - 1 and num[index + 1] == target:
    last = index + 1
    index += 1
print(first, last)
# TC=O(log2(n))
# SC=O(1)
