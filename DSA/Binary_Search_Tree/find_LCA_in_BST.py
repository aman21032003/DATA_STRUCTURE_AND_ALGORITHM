# LCA(x,y)=> path1-> go from x to root and path 2-> go from y to root
# the node where  both path get intersect is knon as LCA


# Binary Search Tree
# left < rigrt <  root
# height of BST==log2(n)    in normal case


# creatind graph(
class node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


n1 = node(9)
n2 = node(3)
n3 = node(11)
n4 = node(2)
n5 = node(7)
n6 = node(10)
n7 = node(15)
n8 = node(4)
n9 = node(8)
n10 = node(14)

root = n1
n1.left = n2
n1.right = n3
n2.left = n4
n2.right = n5
n3.left = n6
n3.right = n7
n5.left = n8
n5.right = n9
n7.left = n10  # end )

#       9
#     /   \
#    3     11
#   / \    / \
#  2   7  10  15
#     / \      /
#    4   8    14
# works on binary tree and also on BST


def solve(node, p, q):
    if node is None:
        return None
    if node == p or node == q:
        return node
    left = solve(node.left, p, q)
    right = solve(node.right, p, q)
    if left is None and right is None:
        return None
    elif left is None:
        return right
    elif right is None:
        return left
    return node.val


x = solve(root, n4, n9)
print(x)
# TC=O(n)
# SP=O(1)
