# # 1. find the maximum height of a tree  (using reccursion)(uses stack)(always use this first)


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


# def height(node):
#     if node == None:
#         return 0
#     left_height = height(node.left)
#     right_height = height(node.right)
#     return 1 + max(left_height, right_height)


# print(height(root))
# #TC=O(n)
# #SP=O(H)

# 2. find the maximum height of a tree  (using itration) (uses queue)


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


def height(node):
    height = 0
    que = deque([])  # deque ued as queue but in and from both end
    que.append(node)
    while len(que) != 0:
        level_size = len(que)
        height += 1
        for _ in range(level_size):
            e = que.popleft()

            if e.left:
                que.append(e.left)
            if e.right:
                que.append(e.right)
    return height


print(height(root))
# #TC=O(n)
# #SP=O(n)
