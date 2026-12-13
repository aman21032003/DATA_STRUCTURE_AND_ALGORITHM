# check a tree is Binary Search Tree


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


class solution:
    def solve(self, node, limit):
        if node is None:
            return True

        if not limit[0] < node.val < limit[1]:
            return False

        left = self.solve(node.left, [limit[0], node.val])
        if left == False:
            return False

        right = self.solve(node.right, [node.val, limit[1]])
        return left and right


obj = solution()
x = obj.solve(root, [float("-inf"), float("inf")])
print(x)
# TC=O(n))
# SP=O(1)
