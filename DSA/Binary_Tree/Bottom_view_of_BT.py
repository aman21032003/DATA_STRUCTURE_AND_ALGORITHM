# print all bottom node in any overhead take the node which comes last in BFS traveesal

# imagine a vertical line at root 1 in right 1 2 3 4 5 in left-1 -2 -3 -4 -5


# creating Tree(
class node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


n1 = node(1)
n2 = node(2)
n3 = node(3)
n4 = node(4)
n5 = node(5)
n6 = node(6)
n7 = node(7)

n1.left = n2
n1.right = n3
n2.left = n4
n2.right = n5
n3.left = n6
n3.right = n7

root = n1  # ) end
# Actual code
from collections import deque

ans = []


def bottomview(root):
    if not root:
        return None
    global ans
    res = {}
    que = deque()
    que.append((root, 0))
    while que:
        e, line = que.popleft()
        #       if line not in res:   (only this line is removed of code of top view)
        res[line] = e.val
        if e.left:
            que.append((e.left, line - 1))
        if e.right:
            que.append((e.right, line + 1))
    for value in sorted(res.items()):
        ans.append(value[1])
    return ans


bottomview(root)
print(ans)
# TC=O(n+nlogn)
# SP=O(2n)
