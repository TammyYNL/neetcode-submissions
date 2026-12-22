class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:

        # adj list
         # undirected, add the edge to both node?
         # which one is the root, any
        # cycle dection
         # dfs
        # fully connected
         # dfs start with one node, any node unvisited?

        adj_list = [[] for _ in range(n)]

        for start,end in edges:
            adj_list[start].append(end)
            adj_list[end].append(start)
        
        visited = set()
        
        def dfs(node, parent) -> bool:
            visited.add(node)
            
            for neighbour in adj_list[node]:
                if neighbour == parent:
                    continue
                if neighbour in visited:
                    return False
                if not dfs(neighbour, node):
                    return False

            return True

        if not dfs(0, -1):
            return False
        if len(visited) < n:
            return False
        return True