# morris algo

# threaded Binary tree = for no back tracking connecting leaf node to root then removing

from typing import Optional, List


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:

        result = []
        current = root

        while current is not None:

            if current.left is None:
                result.append(current.val)
                current = current.right

            else:
                predecessor = current.left

                while predecessor.right is not None and predecessor.right != current:
                    predecessor = predecessor.right

                if predecessor.right is None:
                    # place here  for preorder
                    predecessor.right = current
                    current = current.left

                else:
                    predecessor.right = None
                    result.append(
                        current.val
                    )  # remove this line  and place it at above
                    current = current.right

        return result


# Example Tree
#        1
#         \
#          2
#         /
#        3

root = TreeNode(1)
root.right = TreeNode(2)
root.right.left = TreeNode(3)

sol = Solution()

print(sol.inorderTraversal(root))

# TC=O(n)
# SP=O(1)
