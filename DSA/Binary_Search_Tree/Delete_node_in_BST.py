# delete a node in BST


from typing import Optional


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


def inorder(root):  # before deletion
    if root is None:
        return

    inorder(root.left)
    print(root.val, end=" ")
    inorder(root.right)


print("Inorder after deletion:")
inorder(root)


class Solution:

    def deleteNode(self, root: Optional[node], key: int) -> Optional[node]:

        # If tree is empty
        if root is None:
            return None

        # If root itself is the node to delete
        if root.val == key:
            return self.deletion(root)

        temp = root

        # Search for the node
        while temp is not None:

            # Search in left subtree
            if temp.val > key:

                if temp.left is not None and temp.left.val == key:
                    temp.left = self.deletion(temp.left)
                    break

                else:
                    temp = temp.left

            # Search in right subtree
            else:

                if temp.right is not None and temp.right.val == key:
                    temp.right = self.deletion(temp.right)
                    break

                else:
                    temp = temp.right

        return root

    # Delete the given node
    def deletion(self, node: node) -> Optional[node]:

        # Case 1: No left child
        if node.left is None:
            return node.right

        # Case 2: No right child
        elif node.right is None:
            return node.left

        # Case 3: Both children exist
        else:
            right_child = node.right

            # Find rightmost node in left subtree
            last_right = self.findLastRight(node.left)

            # Attach right subtree
            last_right.right = right_child

            # Left subtree becomes the new root
            return node.left

    # Find rightmost node
    def findLastRight(self, node: node) -> node:

        while node.right is not None:
            node = node.right

        return node


# Delete
solution = Solution()
root = solution.deleteNode(root, 9)


# Print inorder traversal
def inorder(root):  # after deletion
    if root is None:
        return

    inorder(root.left)
    print(root.val, end=" ")
    inorder(root.right)


print("Inorder after deletion:")
inorder(root)
