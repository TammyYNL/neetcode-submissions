# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []

        nodes = deque()
        result = []
        
        nodes.append(root)

        while nodes:
            curLevel = []

            for _ in range(len(nodes)):
                curNode = nodes.popleft()
                curLevel.append(curNode.val)
                if curNode.left:
                    nodes.append(curNode.left)
                if curNode.right:
                    nodes.append(curNode.right)
            result.append(curLevel)
        
        return result