# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        maxSum = float("-inf")

        def dfs(root):
            if not root:
                return 0
            
            leftSum = dfs(root.left)
            rightSum = dfs(root.right)

            passRoot = root.val
            if leftSum > 0:
                passRoot += leftSum
            if rightSum > 0:
                passRoot += rightSum
            nonlocal maxSum
            maxSum = max(maxSum, passRoot)

            oneSide = root.val
            if leftSum >= rightSum and leftSum > 0:
                oneSide += leftSum
            if rightSum > leftSum and rightSum > 0:
                oneSide += rightSum

            return oneSide

        dfs(root)
        return maxSum