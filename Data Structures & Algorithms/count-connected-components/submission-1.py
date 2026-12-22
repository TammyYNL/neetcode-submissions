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
            visited.add(start)
            for neighbor in adj[start]:
                if neighbor not in visited:
                    dfs(neighbor)

        # start from one, dfs, try another one from unvisited, dfs...
        count = 0

        for node in range(n):
            if node not in visited:
                dfs(node)
                count += 1

        return count
