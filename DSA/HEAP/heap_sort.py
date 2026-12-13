# heap sort-> 1. implement max heap from given arr
#             2. extract max value from heap

# 1. buildind a max heap from array


def heapify_down(arr, n, index):
    largest_index = index

    leftchild_index = 2 * index + 1
    rightchild_index = 2 * index + 2

    if leftchild_index < n and arr[leftchild_index] > arr[largest_index]:
        largest_index = leftchild_index

    if rightchild_index < n and arr[rightchild_index] > arr[largest_index]:
        largest_index = rightchild_index

    if largest_index != index:
        arr[largest_index], arr[index] = arr[index], arr[largest_index]
        heapify_down(arr, n, largest_index)


def heap_sort(arr):
    n = len(arr)
    for i in range((n // 2) - 1, -1, -1):
        heapify_down(arr, n, i)

    for last_index in range(n - 1, 0, -1):  # 2. extracton
        arr[0], arr[last_index] = arr[last_index], arr[0]
        heapify_down(arr, last_index, 0)

    return arr


import random

arr = random.sample(range(1, 100), 10)
print(arr)
heap_sort(arr)
print(arr)


# # TC=O(nlog2(n))  # imp
# # SC=O(log2(n))
