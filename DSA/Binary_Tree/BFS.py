# BFS=breadth first search == 1. level order traversal  (uses queue)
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


def bfs(node):
    res = []
    que = deque([])  # deque used as queue but in and out from both end
    que.append(node)
    while len(que) != 0:
        e = que.popleft()
        res.append(e.val)
        if e.left:
            que.append(e.left)
        if e.right:
            que.append(e.right)
    return print(res)


bfs(root)
# TC = O(n)
# SC = O(n)
