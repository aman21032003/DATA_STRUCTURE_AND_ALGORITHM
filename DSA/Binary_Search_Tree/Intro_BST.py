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

print(n5.left.val)

#       9
#     /   \
#    3     11
#   / \    / \
#  2   7  10  15
#     / \      /
#    4   8    14


# graph traversal in inorder


def inorder(root):
    if root == None:
        return

    inorder(root.left)
    print(root.val, end=" ")
    inorder(root.right)


inorder(root)

# TC=O(log2(n))
# SP=O(1)
