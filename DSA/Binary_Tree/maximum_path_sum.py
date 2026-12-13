# give the maximum sum of data of nodes in any  path (consider all path)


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

maxi = float("-inf")


def solve(node):
    global maxi
    if node == None:
        return 0
    left_sum = solve(node.left)
    if left_sum < 0:
        left_sum = 0
    right_sum = solve(node.right)
    if right_sum < 0:
        right_sum = 0
    maxi = max(maxi, left_sum + node.val + right_sum)
    return node.val + max(left_sum, right_sum)


solve(root)
print(maxi)

# TC=O(n)
# SP=O(H) # stack space
