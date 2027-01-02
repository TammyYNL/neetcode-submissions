# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        numNode = 0

        def dfs(node):
            nonlocal numNode

            if not node:
                return -1

            leftResult = dfs(node.left)
            if leftResult >= 0:
                return leftResult

            numNode += 1
            if numNode == k:
                return node.val
            
            rightResult = dfs(node.right)
            if rightResult >= 0:
                return rightResult
            
            return -1

        return dfs(root)
