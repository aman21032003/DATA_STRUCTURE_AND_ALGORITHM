# heapify the max heap = exchange max value of heap with another value than
#                        change the haep to satisfy its max heap property


# heapify down => add at top then sattel in downword direction
# heapify up   => add at down then sattel in upword direction

arr = [10, 7, 6, 4, 5, 4, 5, 3, 2]


def heapify(arr, index, val):
    arr[index] = val
    if arr[index] > val:
        heapify_down(arr, index)
    else:
        heapify_up(arr, index)

    return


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


def heapify_up(arr, index):
    parent_index = (index - 1) // 2

    if index > 0 and arr[index] > arr[parent_index]:
        arr[index], arr[parent_index] = arr[parent_index], arr[index]
        heapify_up(arr, parent_index)


heapify(arr, 7, 15)
print(arr)
# # TC=O(log2(n))
# # SC=O(log2(n))
