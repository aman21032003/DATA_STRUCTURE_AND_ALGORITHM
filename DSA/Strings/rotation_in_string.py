# 1. create goal string from given string only by rotation

s = "abcde"
goal = "cdeab"


def func():
    if len(s) != len(goal):
        return False
    curr = s
    n = len(curr)
    for i in range(n):
        if curr == goal:
            return True
        curr = curr[-1] + curr[:-1]
    return False


print(func())
# # TC=O(n*n)
# # SC=O(n)

# 1. create goal string from given string only by rotation
# logic-> add same string to given string than checj goal string in it
s = "abcde"
goal = "cdeab"


def func():
    if len(s) != len(goal):
        return False
    curr = s + s
    if goal in curr:
        return True
    return False


print(func())
# # TC=O(2n)
# # SC=O(2n)
