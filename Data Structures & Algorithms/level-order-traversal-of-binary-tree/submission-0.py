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
        levelCount = 1

        while nodes:
            curLevel = []
            nextLevelCount = 0

            for _ in range(levelCount):
                curNode = nodes.popleft()
                curLevel.append(curNode.val)
                if curNode.left:
                    nodes.append(curNode.left)
                    nextLevelCount += 1
                if curNode.right:
                    nodes.append(curNode.right)
                    nextLevelCount += 1
            result.append(curLevel)
            levelCount = nextLevelCount
        
        return result