class Solution:
    def maxProbability(self, n: int, edges: List[List[int]], succProb: List[float], start_node: int, end_node: int) -> float:
        # adj list, one edge in both node
        adj = {i:[] for i in range(n)}
        for i in range(len(edges)):
            a, b = edges[i]
            prob = succProb[i]
            adj[a].append((b,prob))
            adj[b].append((a,prob))
        # init max heap
        maxHeap = []
        heapq.heappush(maxHeap, (-1, start_node))
        visited = set()
        # greedy, max accumulated prob each time
        while maxHeap:
            negProb, node = heapq.heappop(maxHeap)
            if node in visited:
                continue
                
            prob = -1 * negProb
            if node == end_node:
                return prob
            visited.add(node)

            for edge, edgeProb in adj[node]:
                if edge in visited:
                    continue
                heapq.heappush(maxHeap, (edgeProb * negProb, edge))

        return 0