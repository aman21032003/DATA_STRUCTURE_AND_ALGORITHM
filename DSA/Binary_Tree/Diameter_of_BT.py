# diameter = longest path to  one node to another node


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
dia = 0


def diameter(node):
    global dia
    if node == None:
        return 0
    left_height = diameter(node.left)
    right_height = diameter(node.right)
    dia = max(dia, left_height + right_height)
    return 1 + max(left_height, right_height)


diameter(root)
print(dia)
# TC=O(n)
# SP=O(H)
