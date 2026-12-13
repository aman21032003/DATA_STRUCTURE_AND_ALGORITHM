# # 1. return all right side nodes of each level    (using BFS)


# # creating Tree(
# class node:
#     def __init__(self, val):
#         self.val = val
#         self.left = None
#         self.right = None


# n1 = node(1)
# n2 = node(2)
# n3 = node(3)
# n4 = node(4)
# n5 = node(5)
# n6 = node(6)
# n7 = node(7)

# n1.left = n2
# n1.right = n3
# n2.left = n4
# n2.right = n5
# n3.left = n6
# n3.right = n7

# root = n1  # ) end

# # Actual code

# from collections import deque

# que = deque()
# res = []
# que.append(root)
# while len(que) != 0:
#     level_size = len(que)
#     for i in range(level_size):
#         node = que.popleft()
#         if i == level_size - 1:
#             res.append(node.val)
#         if node.left:
#             que.append(node.left)
#         if node.right:
#             que.append(node.right)
# print(res)
# # TC=O(n)
# # SP=O(n)

# 2. return all right side nodes of each level (using DFS)  (reverse post order traversal)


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


def rightview(node, level, ans):
    if not node:
        return
    if len(ans) == level:
        ans.append(node.val)
    if node.right:
        rightview(node.right, level + 1, ans)
    if node.left:
        rightview(node.left, level + 1, ans)


res = []
rightview(root, 0, res)
print(res)
# # TC=O(n)
# # SP=O(H)
