# min heap(array is given)
# logic-> treat the array as normal array and use code of buildind max heap from array
arr = [2, 4, 7, 6, 10, 9, 11, 9]

n = len(arr)


def heapify_down(arr, index):
    n = len(arr)

    largest_index = index

    leftchild_index = 2 * index + 1
    rightchild_index = 2 * index + 2

    if leftchild_index < n and arr[leftchild_index] > arr[largest_index]:
        largest_index = leftchild_index

    if rightchild_index < n and arr[rightchild_index] > arr[largest_index]:
        largest_index = rightchild_index

    if largest_index != index:
        arr[largest_index], arr[index] = arr[index], arr[largest_index]
        heapify_down(arr, largest_index)


for i in range((n // 2) - 1, -1, -1):
    heapify_down(arr, i)

print(arr)

# # TC=O(n)  # imp
# # SC=O(log2(n))
