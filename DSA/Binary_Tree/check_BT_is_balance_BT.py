# in question if the difference if left and right subtree is more than 1 return false else true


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


def height(node):
    if node == None:
        return 0
    left_height = height(node.left)
    if left_height == -1:
        return -1
    right_height = height(node.right)
    if right_height == -1:
        return -1
    if abs(left_height - right_height) > 1:
        return -1
    return 1 + max(left_height, right_height)


x = height(root)
if x == -1:
    print("not balanced")
else:
    print(" balanced")

# TC=O(n)
# SP=O(H)
