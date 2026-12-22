# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        
        def balancedHelper(node):
            if not node:
                return (True, 0)
            
            leftBalanced, leftHeight = balancedHelper(node.left)
            rightBalanced, rightHeight = balancedHelper(node.right)
            heightDiff = abs(leftHeight - rightHeight)
            balanced = leftBalanced and rightBalanced and heightDiff <=1
            
            return (balanced, max(leftHeight, rightHeight)+1)
        
        return balancedHelper(root)[0]
