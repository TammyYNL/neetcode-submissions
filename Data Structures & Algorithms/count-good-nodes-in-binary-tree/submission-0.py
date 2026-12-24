# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        total = 0

        def goodNode(curNode, largest):
            if curNode is None:
                return
            
            if curNode.val >= largest:
                nonlocal total
                total += 1

            goodNode(curNode.left, max(largest, curNode.val))
            goodNode(curNode.right, max(largest, curNode.val))

        goodNode(root, float("-inf"))
        return total