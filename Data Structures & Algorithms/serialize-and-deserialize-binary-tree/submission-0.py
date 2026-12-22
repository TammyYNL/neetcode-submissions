# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        result = []
        queue = deque()
        queue.append(root)

        while queue:
            cur = queue.popleft()
            if cur:
                result.append(str(cur.val))
                queue.append(cur.left)
                queue.append(cur.right)
            else:
                result.append("null")
        
        return ",".join(result)

    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:

        def createNode(val):
            if val == "null":
                return None
            return TreeNode(int(val))

        nodes = data.split(",")
        root = createNode(nodes[0])
        queue = deque()
        queue.append(root)

        index = 1
        while index < len(nodes):
            cur = queue.popleft()
            if cur:
                cur.left = createNode(nodes[index])
                queue.append(cur.left)
                index += 1
                cur.right = createNode(nodes[index])
                queue.append(cur.right)
                index += 1
        
        return root
            
