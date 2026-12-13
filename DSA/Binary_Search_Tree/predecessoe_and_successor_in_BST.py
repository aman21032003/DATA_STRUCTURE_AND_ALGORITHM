# predecessor-> greatest value <= x
# successor  -> smallest value => x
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


class solution:
    def findpresuc(self, root, key):
        pre = self.findpre(root, key)
        suc = self.findsuc(root, key)
        return [pre, suc]

    def findpre(self, root, key):
        pre = None
        curr = root

        while curr:
            if curr.val < key:
                pre = curr
                curr = curr.right
            else:
                curr = curr.left

        return pre.val

    def findsuc(self, root, key):
        suc = None
        curr = root

        while curr:
            if curr.val > key:
                suc = curr
                curr = curr.left
            else:
                curr = curr.right

        return suc.val


key = 5
obj = solution()
x = obj.findpresuc(root, key)
print(x)
# TC=O(log2(n))
# SP=O(1)
