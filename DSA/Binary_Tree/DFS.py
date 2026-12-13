# DFS=depth first search   (uses stack)
# 2.pre order      root left right
# 1.in order       left root right
# 3.post order     left right root


# # 1. pre order traversal  (root left right)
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
# root=n1 # ) end
# # Actual code


# def post_order(node):
#     if node == None:
#         return

#     print(node.val, end=" ")
#     post_order(node.left)
#     post_order(node.right)


# post_order(root)
# # TC = O(n)
# # SC = O(H)  h==height of tree


# # 2. in order traversal  (left root right)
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
# root=n1 # ) end
# # Actual code


# def in_order(node):
#     if node == None:
#         return

#     in_order(node.left)
#     print(node.val, end=" ")
#     in_order(node.right)


# in_order(root)
# # TC = O(n)
# # SC = O(H)  h==height of tree


# 3. post order traversal  (left right root)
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


def post_order(node):
    if node == None:
        return

    post_order(node.left)
    post_order(node.right)
    print(node.val, end=" ")


post_order(root)
# TC = O(n)
# SC = O(H)  h==height of tree
