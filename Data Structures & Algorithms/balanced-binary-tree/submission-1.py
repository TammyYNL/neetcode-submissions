# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        
        # -1 means not balanced
        def balancedHelper(node):
            if not node:
                return 0
            
            left = balancedHelper(node.left)
            if left == -1:
                return -1
            right = balancedHelper(node.right)
            if right == -1:
                return -1

            diff = abs(left-right)
            if diff > 1:
                return -1
            
            return max(left, right) + 1
        
        return balancedHelper(root) != -1
