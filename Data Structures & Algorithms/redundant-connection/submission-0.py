class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges)
        parents = [i for i in range(n+1)]

        def find(node):
            parent = parents[node]
            while parent != node:
                parents[node] = parents[parent]
                node = parent
                parent = parents[parent]
            return node

        for a, b in edges:
            parentA = find(a)
            parentB = find(b)
            if parentA == parentB:
                return [a,b]
            
            parents[parentA] = parentB
                