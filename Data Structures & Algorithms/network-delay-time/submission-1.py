class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:

        # build adj list
        adj = {i: [] for i in range(1, n+1)}
        for (u,v,t) in times:
            adj[u].append((v,t))

        # init minHeap, distance dict
        minHeap = [(0,k)]
        visited = set()
        maxDistance = 0

        # until minHeap empty
        while minHeap:
            distance, node = heapq.heappop(minHeap)
            if node in visited:
                continue
            visited.add(node)
            maxDistance = distance
            if len(visited) == n:
                return maxDistance

            for v,t in adj[node]:
                if v in visited:
                    continue
                vDistance = distance + t
                heapq.heappush(minHeap, (vDistance, v))

        # result result
        if len(visited) < n:
            return -1
        return maxDistance
