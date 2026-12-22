# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:

        def isValid(node, lower_bound, upper_bound) -> bool:
            if node == None:
                return True

            leftValid = True
            rightValid = True

            if node.left:
                if node.left.val > lower_bound and node.left.val < node.val:
                    leftValid = isValid(node.left, lower_bound, node.val)
                else:
                    return False

            if node.right:
                if node.right.val > node.val and node.right.val < upper_bound:
                    rightValid = isValid(node.right, node.val, upper_bound)
                else:
                    return False

            return leftValid and rightValid

        return isValid(root, -1000000001, 1000000001)