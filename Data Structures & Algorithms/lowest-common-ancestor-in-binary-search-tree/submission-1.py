# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        result = None

        def findNode(start):
            nonlocal result

            if not start: 
                return 0

            leftResult = findNode(start.left)
            if leftResult == 2:
                return 2
            rightResult = findNode(start.right)

            if start == p or start == q:
                if leftResult == 1 or rightResult == 1:
                
                    result = start
                return leftResult + rightResult + 1
            
            if leftResult == 1 and rightResult == 1:
                result = start
            
            return leftResult + rightResult

        findNode(root)

        return result