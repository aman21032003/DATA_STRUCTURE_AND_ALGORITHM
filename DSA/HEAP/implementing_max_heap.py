# All element smaller then root node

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


def insert(key):
    arr.append(key)
    n = len(arr)
    heapify_up(arr, n - 1)


def changekey(index, new_val):
    if arr[index] > new_val:
        arr[index] = new_val
        heapify_up(arr, index)
    else:
        arr[index] = new_val
        heapify_down(arr, index)


def extractmax():
    n = len(arr)
    if len(arr) == 0:
        print("empty")
        return
    max = arr[0]
    arr[0], arr[n - 1] = arr[n - 1], arr[0]
    arr.pop()
    print(max)
    if len(arr) > 0:
        heapify_down(arr, 0)


def isempty():
    if len(arr) == 0:
        print("empty")
    else:
        print("not empty")


def getmax():
    print(arr[0])


def heapsize():
    print(len(arr))


insert(20)
heapify(arr, 7, 15)
print(arr)
extractmax()
getmax()
isempty()
heapsize()
insert(20)

# # TC=O(log2(n)+n)
# # SC=O(log2(n)+n)
