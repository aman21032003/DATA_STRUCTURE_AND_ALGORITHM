# find kth smallest value in graph
# kth largest value== (n-k)th smallest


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

# inorder on BST gives sorted list of graph

k = 5
list = []


def inorder(root):
    if root == None:
        return

    inorder(root.left)
    list.append(root.val)
    inorder(root.right)


inorder(root)

print(list)
print(list[k - 1])
# TC=O(log2(n))
# SP=O(n)  for better SC use morris algo
