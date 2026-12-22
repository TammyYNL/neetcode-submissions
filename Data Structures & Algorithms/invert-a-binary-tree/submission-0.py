# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        self.invertNode(root)
        return root
        
        
    def invertNode(self, node: Optional[TreeNode]):
        if node == None:
            return

        leftNode = node.left
        rightNode = node.right
        node.left = rightNode
        node.right = leftNode

        self.invertNode(leftNode)
        self.invertNode(rightNode)