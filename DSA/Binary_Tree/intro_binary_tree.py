# Binary Tree
# at most 2 children (0,1,2)
# part of a tree is subtree
# root= starting node
# ancesstors=previous generation
# leaf_node=node with 0 chidren


##type of B.T.

# 1.full BT= a tree with exact 2 or 0 childrens

# 2.complete BT = 1.all node is ahve 2 childre except last node
#               = 2.last level has all the node to extreme left side

# 3.Perfect BT = 1. all leaf node are at same level
#              = 2. all non leaf node must have 2 children

# 4.balance BT = 1.height difference between left and right subtree must be max 1 for all node

# 5.degenerate BT = exactly one child for each node


# code implementetion of BT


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
n1.left = node(2)
n1.right = node(3)
n2.left = node(4)
n2.right = node(5)
n3.left = node(6)
n3.right = node(7)
print(n1.val)
