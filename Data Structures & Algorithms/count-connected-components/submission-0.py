class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        # adj list
        adj = [[] for _ in range(n)]
        for from_node, to_node in edges:
            adj[from_node].append(to_node)
            adj[to_node].append(from_node)

        # visited set
        visited = set()

        # dfs
        def dfs(start):
            for neighbor in adj[start]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    dfs(neighbor)

        # start from one, dfs, try another one from unvisited, dfs...
        result = 0
        index = 0
        while len(visited) < n:
            if index in visited:
                index += 1
                continue
            
            visited.add(index)
            dfs(index)
            result += 1

        return result
