"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
            
        queue = deque([node])
        copied = {node: Node(node.val)}

        while queue:
            cur = queue.popleft()

            copyNeighborsList = []
            for neighbor in cur.neighbors:
                if neighbor not in copied:
                    queue.append(neighbor)
                    copied[neighbor] = Node(neighbor.val)
                copied[cur].neighbors.append(copied[neighbor])
            
        return copied[node]