# implementetion of function to get min value from data of O(1)
item = []


def push(val):
    if len(item) == 0:
        item.append([val, val])
    else:
        mini = min(val, item[-1][1])
        item.append([val, mini])


def getmin():
    if len(item) == 0:
        return 0
    return item[-1][1]


def pop():
    if len(item) == 0:
        return 0
    item.pop()


push(10)
push(20)
push(30)
push(0)
print(getmin())
# # TC=O(1)
# # SC=O(1)
