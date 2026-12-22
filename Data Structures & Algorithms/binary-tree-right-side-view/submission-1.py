# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if root == None:
            return []
            
        queue = deque()
        queue.append(root)
        result = []

        while queue:
            nodeInLevel = len(queue)
            for i in range(nodeInLevel):
                cur = queue.popleft()
                if cur.left != None:
                    queue.append(cur.left)
                if cur.right != None:
                    queue.append(cur.right)
                if i == nodeInLevel-1:
                    result.append(cur.val)

        return result
