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
            
        queue = deque()
        rootCopy = Node(node.val)
        queue.append((node, rootCopy))
        copied = {}
        copied[node] = rootCopy

        while len(queue) > 0:
            cur, copy = queue.popleft()
            copyNeighborsList = []
            for neighbor in cur.neighbors:
                if neighbor not in copied:
                    copyNeighbor = Node(neighbor.val)
                    queue.append((neighbor, copyNeighbor))
                    copied[neighbor] = copyNeighbor
                else:
                    copyNeighbor = copied[neighbor]
                copyNeighborsList.append(copyNeighbor)
            copy.neighbors = copyNeighborsList
            
        return rootCopy